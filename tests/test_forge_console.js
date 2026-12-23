#!/usr/bin/env node
/* Forge Live Console — headless DOM test for ai.html (run: node tests/test_forge_console.js) */
const path = require("path");
const { chromium } = require("/home/z/.npm-global/lib/node_modules/playwright");

(async () => {
  const browser = await chromium.launch({ args: ["--no-sandbox"] });
  const page = await browser.newPage({ viewport: { width: 1360, height: 900 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push("pageerror: " + e.message));
  page.on("console", (m) => { if (m.type() === "error") errors.push("console: " + m.text()); });

  await page.goto("file://" + path.join(__dirname, "..", "ai.html"), { waitUntil: "load" });

  const t = (name, cond) => console.log((cond ? "PASS" : "FAIL") + " — " + name) || (cond || (process.exitCode = 1));

  // 1. console hidden initially
  t("console hidden initially", await page.$eval("#ocw", (el) => el.hidden === true));

  // 2. ocOpen(5) shows console, builds 5 cells, timer starts, tip renders
  await page.evaluate(() => { ocOpen(5); ocLog("Pipeline shuru — topic: <b>test</b>"); });
  t("console visible after ocOpen", await page.$eval("#ocw", (el) => el.hidden === false));
  t("5 scene cells built", await page.$$eval("#ocstrip .cell", (els) => els.length === 5));
  t("tip rendered", await page.$eval("#octip", (el) => el.textContent.includes("Tip")));
  t("log has pipeline line", await page.$eval("#oclog", (el) => el.children.length >= 1 && el.textContent.includes("Pipeline shuru")));
  t("chips reset to default", await page.$eval("#occh0", (el) => el.className === "chip"));

  // 3. stage + pct + now
  await page.evaluate(() => { ocChip(0, "on"); ocPct(37.4); ocNow("Test chal raha hai…"); });
  t("chip on state", await page.$eval("#occh0", (el) => el.classList.contains("on")));
  t("bar width 37%", await page.$eval("#ocbar2", (el) => Math.abs(parseFloat(el.style.width) - 37.4) < 0.1));
  t("pct label 37%", await page.$eval("#ocpct", (el) => el.textContent === "37%"));
  t("ETA shown while running", await page.$eval("#oceta", (el) => el.textContent.includes("baaki")));
  t("now line updated", await page.$eval("#ocnow", (el) => el.textContent.includes("Test chal raha")));

  // 4. log classes + autoscroll cap
  await page.evaluate(() => { for (let i = 0; i < 45; i++) ocLog("line " + i, i % 3 === 0 ? "ok" : i % 3 === 1 ? "warn" : ""); });
  t("log capped at 40", await page.$eval("#oclog", (el) => el.children.length === 40));
  t("log ok class applied", await page.$eval("#oclog div.ok", (el) => el.className === "ok"));

  // 5. scene cell states + badge
  await page.evaluate(() => { ocCell(0, "work"); ocCell(1, "done"); ocCell(2, "fail"); ocBadge(1, "🎙"); });
  t("cell work class", await page.$eval("#occell0", (el) => el.classList.contains("work")));
  t("cell done class", await page.$eval("#occell1", (el) => el.classList.contains("done")));
  t("cell fail class", await page.$eval("#occell2", (el) => el.classList.contains("fail")));
  t("badge added", await page.$eval("#occell1 .badge", (el) => el.textContent === "🎙"));

  // 6. thumbnail draw from a generated image
  const thumbOk = await page.evaluate(async () => {
    const cv = document.createElement("canvas"); cv.width = 200; cv.height = 112;
    const ctx = cv.getContext("2d"); ctx.fillStyle = "#e0503c"; ctx.fillRect(0, 0, 200, 112);
    const img = new Image();
    await new Promise((res) => { img.onload = res; img.src = cv.toDataURL(); });
    ocThumb(3, img);
    const c = document.getElementById("occell3");
    return c.style.backgroundImage.startsWith("url(\"data:image/jpeg") && c.querySelector(".num").style.display === "none";
  });
  t("thumb dataURL set + num hidden", thumbOk);

  // 7. ocDone state
  await page.evaluate(() => ocDone());
  t("done: fin class", await page.$eval("#ocw", (el) => el.classList.contains("fin")));
  t("done: chip done", await page.$eval("#occh3", (el) => el.classList.contains("done")));
  t("done: bar 100%", await page.$eval("#ocpct", (el) => el.textContent === "100%"));
  t("done: ETA ho gaya", await page.$eval("#oceta", (el) => el.textContent.includes("ho gaya")));

  // 8. ocFail state
  await page.evaluate(() => ocFail("Test fail message."));
  t("fail: fail class + msg", await page.$eval("#ocw", (el) => el.classList.contains("fail") && document.getElementById("ocnow").textContent.includes("Test fail")));

  // 9. ocScenes rebuild (LLM script count mismatch path)
  await page.evaluate(() => ocScenes(8));
  t("ocScenes rebuild 8", await page.$$eval("#ocstrip .cell", (els) => els.length === 8));

  // 10. ocFmt padding
  t("ocFmt pads seconds", await page.evaluate(() => ocFmt(65000) === "1:05" && ocFmt(5000) === "0:05"));

  // 11. oneClick guard: empty topic -> warning, console not opened
  await page.reload({ waitUntil: "load" });
  await page.click("#ocbtn");
  await page.waitForTimeout(120);
  t("empty topic warning", await page.$eval("#ocstat", (el) => el.textContent.includes("Pehle topic likho")));
  t("console still hidden on guard", await page.$eval("#ocw", (el) => el.hidden === true));

  // 12. cancel path: start with topic (template script, no key) then cancel
  await page.evaluate(() => { document.getElementById("octopic").value = "test topic ai se video"; });
  await page.evaluate(() => { document.getElementById("ocvmode").value = "silent"; document.getElementById("ocmusic").checked = false; });
  // stub image loading to resolve null quickly (no network)
  await page.evaluate(() => { window.forgeLoadImg = () => Promise.resolve(null); });
  await page.click("#ocbtn");
  await page.waitForTimeout(400);
  const cancelResult = await page.evaluate(async () => {
    // wait until template script done & console open
    for (let i = 0; i < 40; i++) {
      if (!document.getElementById("ocw").hidden && document.getElementById("oclog").children.length >= 2) break;
      await new Promise((r) => setTimeout(r, 100));
    }
    FORGE.cancel = true; // voice/images loops check this at next iteration
    await new Promise((r) => setTimeout(r, 600));
    return {
      failShown: document.getElementById("ocw").classList.contains("fail"),
      btnReset: document.getElementById("ocbtn").textContent.includes("EK CLICK"),
      logCount: document.getElementById("oclog").children.length,
      demoWarned: Array.from(document.getElementById("oclog").children).some((el) => el.textContent.includes("DEMO script"))
    };
  });
  t("cancel -> console fail state", cancelResult.failShown);
  t("cancel -> button reset", cancelResult.btnReset);
  t("cancel -> log captured steps", cancelResult.logCount >= 2);
  t("cancel -> DEMO template warning logged", cancelResult.demoWarned);

  // 13. review-fix additions: voice modes, uploads, pollinations token
  await page.evaluate(() => { document.getElementById("ocvmode").value = "auto"; });
  t("voice mode select: 3 options, auto default", await page.$eval("#ocvmode", (el) => el.options.length === 3 && el.value === "auto"));
  t("photos upload input present", !!await page.$("#ocphotos"));
  t("pollinations token field present", !!await page.$("#ocptoken"));
  t("token roundtrip via ocPTStore/ocPT", await page.evaluate(() => { ocPTStore("  tok_abc "); const v = ocPT() === "tok_abc"; localStorage.removeItem("cas_poll_token"); return v; }));
  t("imgUrl: token only when stored+requested", await page.evaluate(() => {
    const clean = ocPT() === "";
    const u1 = imgUrl(true); ocPTStore("tok123");
    const u2 = imgUrl(true); const u3 = imgUrl(false);
    localStorage.removeItem("cas_poll_token");
    return clean && !u1.includes("token=") && u2.includes("token=tok123") && !u3.includes("token=");
  }));
  t("ocGoogleURL honors tl param", await page.evaluate(() => decodeURIComponent(ocGoogleURL("dosto", "hi")).includes("tl=hi") && decodeURIComponent(ocGoogleURL("hello", "en")).includes("tl=en")));

  // 14. visual snapshot of console open state
  await page.evaluate(() => ocOpen(5));
  await page.evaluate(() => { ocChip(0, "done"); ocChip(1, "on"); ocPct(46); ocNow("Scene 3/5 ki AI image Pollinations se ban rahi hai — 10-30 sec lagte hain…"); ocLog("✓ Scene 2 image aa gayi (11.2s) — thumbnail console me dekho", "ok"); ocLog("🖼️ Scene 3 ki image generate ho rahi hai…"); });
  await page.waitForTimeout(300);
  const box = await page.$eval("#ocw", (el) => { const r = el.getBoundingClientRect(); return { w: r.width, h: r.height, top: r.top }; });
  console.log("console box:", JSON.stringify(box));
  await page.evaluate(() => document.getElementById("ocw").scrollIntoView({ block: "center" }));
  await page.waitForTimeout(250);
  await page.screenshot({ path: "/tmp/render/forge-console.png" });

  // 15. hardening round (2026-12-23): hook scorer, echo sanitizer, worker tick, live title, bar sync
  await page.reload({ waitUntil: "load" });
  t("hook scorer: statistic formula scores", await page.evaluate(() => vfHookScore("97% log ye galti karte hain aur 6 mahine me sab badal jata hai").score >= 20));
  t("hook scorer: intro-style penalized", await page.evaluate(() => vfHookScore("Dosto, aaj hum baat karenge earbuds ke bare me").score <= 5));
  t("hook scorer: short flagged", await page.evaluate(() => vfHookScore("hi").short === true));
  t("stripEcho: fence + label + echo", await page.evaluate(() => stripEcho("```html\nx\n```") === "x" && stripEcho("Assistant: b") === "b" && stripEcho("You are the engine. c") === "c"));
  t("ocParseJSON: echo-wrapped JSON", await page.evaluate(() => { const j = ocParseJSON('thinking {"title":"X","scenes":[{"narration":"kuch line yahan","img":"b"}]} done'); return j && j.scenes.length === 1; }));
  t("worker tick created (background-safe)", await page.evaluate(() => new Promise((res) => { const w = vfWorkerTick(30, () => { w.terminate(); res(true); }); if (!w) res(false); setTimeout(() => res(false), 2000); })));
  await page.evaluate(() => ocOpen(3));
  await page.evaluate(() => ocSet(46, "Step 3/4 — scene 2/3 ki AI image ban rahi hai…"));
  t("ocSet mirrors to console bar + title", await page.evaluate(() => document.getElementById("ocbar2").style.width === "46%" && document.getElementById("ocpct").textContent === "46%" && document.title.includes("46%")));
  await page.evaluate(() => ocDone());
  t("done: tab title shows ready", await page.evaluate(() => document.title.includes("Video ready")));
  t("pipeline table is horizontally scrollable (no 375px overflow)", await page.$eval("table", (el) => getComputedStyle(el).overflowX === "auto"));
  await page.setViewportSize({ width: 375, height: 812 });
  await page.waitForTimeout(200);
  t("no page-level h-overflow at 375px", await page.evaluate(() => document.documentElement.scrollWidth <= 375));

  console.log("page errors: " + (errors.length ? "\n" + errors.join("\n") : "none"));
  if (errors.length) process.exitCode = 1;
  await browser.close();
})().catch((e) => { console.error("TEST CRASH:", e.message); process.exit(1); });
