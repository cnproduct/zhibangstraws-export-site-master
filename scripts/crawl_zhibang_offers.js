const path = require("path");
(async () => {
  const fs = await import('node:fs/promises');
  const task = await taskSpace("zhibang-crawl");
  const page = task.page("p1");

  const categories = [
    { name: "螺旋吸管", selector: 'div[title="螺旋吸管"]', hub: "spiral-drinking-straws" },
    { name: "硅胶吸管帽", selector: 'div[title="硅胶吸管帽"]', hub: "silicone-straw-covers" },
    { name: "钥匙扣", selector: 'div[title="钥匙扣"]', hub: "party-keychains-favors" },
    { name: "吸管+钥匙扣", selector: 'div[title="吸管+钥匙扣"]', hub: "straw-keychain-combo-sets" },
    { name: "闪亮-螺旋吸管", selector: 'div[title="闪亮-螺旋吸管"]', hub: "glitter-spiral-straws" },
    { name: "笔", selector: 'div[title="笔"]', hub: "novelty-retractable-gel-pens" }
  ];

  const allOffers = [];

  for (const cat of categories) {
    console.log(`[CRAWL] Navigating for category: ${cat.name}...`);
    // Go to shop home first to reset category menu if needed
    await page.goto("https://shop8396m04208a78.1688.com/", { waitUntil: 'domcontentloaded', timeout: 25000 }).catch(() => {});
    await page.waitForTimeout(2500);

    // Click category
    const clicked = await page.evaluate((sel) => {
      const el = document.querySelector(sel);
      if (el) {
        el.click();
        return true;
      }
      return false;
    }, cat.selector);

    console.log(`[CRAWL] Category ${cat.name} click status:`, clicked);
    await page.waitForTimeout(3500);

    // Scroll down to load images
    await page.evaluate(async () => {
      for (let y = 0; y <= document.body.scrollHeight; y += 500) {
        window.scrollTo(0, y);
        await new Promise(r => setTimeout(r, 150));
      }
    });
    await page.waitForTimeout(1500);

    // Extract items
    const items = await page.evaluate((catInfo) => {
      const found = [];
      const els = document.querySelectorAll('*');
      els.forEach(el => {
        const text = (el.innerText || '').trim();
        if (text.includes('¥') && text.length > 15 && text.length < 350) {
          const lines = text.split('\n').map(s => s.trim()).filter(Boolean);
          const title = lines.find(l => l.length > 6 && !l.startsWith('¥') && !l.includes('已售') && !l.includes('发货') && !l.includes('新人价') && !l.includes('混批')) || lines[0];
          
          let img = '';
          const imgEl = el.querySelector('img') || (el.parentElement ? el.parentElement.querySelector('img') : null);
          if (imgEl) {
            img = imgEl.src || imgEl.getAttribute('data-src') || imgEl.getAttribute('data-lazyload-src') || '';
            if (img.startsWith('data:image')) {
              img = imgEl.getAttribute('data-src') || imgEl.getAttribute('data-lazyload-src') || '';
            }
          }

          const price = lines.find(l => l.startsWith('¥') || l.startsWith('￥')) || '';
          const sales = lines.find(l => l.includes('已售')) || '';

          if (title && title.length > 5 && !found.find(x => x.title === title)) {
            found.push({
              title,
              category: catInfo.name,
              hub: catInfo.hub,
              price,
              sales,
              img,
              lines
            });
          }
        }
      });
      return found;
    }, cat);

    console.log(`[CRAWL] Extracted ${items.length} items for ${cat.name}`);
    for (const it of items) {
      if (!allOffers.find(x => x.title === it.title)) {
        allOffers.push(it);
      }
    }
  }

  console.log(`[CRAWL] Total unique offers crawled: ${allOffers.length}`);
  const outPath = path.resolve(__dirname, "../raw_crawl/zhibang_raw_offers.json");
  await fs.writeFile(outPath, JSON.stringify(allOffers, null, 2), 'utf-8');
  console.log(`[CRAWL] Saved to ${outPath}`);
})();
