/* 长目录跟随：目录超一屏、且在对应 index.html 里引用了本文件的篇目才需要。
   git 历史上原先只有 pytorch-primer；另对估高明显超屏的新增长目录（如 what-I-believe）加引用。
   其他长目录篇若也要跟读，先量目录高度再加 <script src="../toc-follow.js" defer>。
   宽屏时目录在左栏单独滚动（site.css 第六节：.toc details 设了 max-height 和 overflow-y: auto）。
   正文上下读时，高亮的当前项会跑出目录可见区域。CSS 只能变色，不能让滚动区域自己跟，
   所以页面滚动停下后，把当前项滚回目录可视区（往上读、往下读都处理）。
   当前项用 :target-current，不另算；浏览器不支持该伪类时不做事 */
(() => {
  const box = document.querySelector(".toc details");
  if (!box) return;
  let timer;

  function follow() {
    let cur;
    try {
      cur = box.querySelector("a:target-current");
    } catch {
      return;
    }
    if (!cur) return;
    const b = box.getBoundingClientRect();
    const c = cur.getBoundingClientRect();
    const margin = 40;
    if (c.top < b.top + margin) box.scrollTop -= b.top + margin - c.top;
    else if (c.bottom > b.bottom - margin) box.scrollTop += c.bottom - (b.bottom - margin);
  }

  function scheduleFollow() {
    clearTimeout(timer);
    timer = setTimeout(follow, 100);
  }

  addEventListener("scroll", scheduleFollow, { passive: true });
  addEventListener("hashchange", scheduleFollow);
  if (document.readyState === "loading") {
    addEventListener("DOMContentLoaded", scheduleFollow);
  } else {
    scheduleFollow();
  }
})();