const textPath = document.getElementById("scrolling-text");

window.addEventListener("scroll", () => {
  const scrollTop = window.scrollY;
  const docHeight = document.body.scrollHeight - window.innerHeight;
  const scrollPercent = scrollTop / docHeight;

  const offset = scrollPercent * 100;
  textPath.setAttribute("startOffset", `${offset}%`);
});





const el = document.getElementById("text");

function startTyping() {
  el.classList.add("typing");

   setTimeout(() => {
    el.classList.remove("typing");
    el.style.width = "0"; // bağlanma efekti
  }, 3000);

  // 5 saniyə sonra yenidən aç
  setTimeout(() => {
    el.style.width = "16ch";
    void el.offsetWidth; // reset animation (vacibdir)
    startTyping();
  }, 5000);
}

// Başlat
startTyping();
 




 


function switchMainTab(evt, tabId) {
  document.querySelectorAll('.main-tab').forEach(btn => btn.classList.remove('active'));
  evt.currentTarget.classList.add('active');

  document.querySelectorAll('.tab-section').forEach(section => {
    section.classList.remove('active');
  });

  document.getElementById(tabId).classList.add('active');

   
  const firstTab = document.querySelector(`#${tabId} .category-tab`);
  if (firstTab) firstTab.click();
}

function openTab(evt, tabId) {
  const parent = evt.currentTarget.closest('.tab-section');

  const tabs = parent.querySelectorAll('.category-tab');
  const contents = parent.querySelectorAll('.menu-content');

  tabs.forEach(tab => tab.classList.remove('active'));
  contents.forEach(content => content.classList.remove('active'));

  evt.currentTarget.classList.add('active');
  parent.querySelector(`#${tabId}`).classList.add('active');
}