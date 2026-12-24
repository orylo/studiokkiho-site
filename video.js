// 누를 때만 YouTube를 불러온다
document.querySelectorAll('[data-video]').forEach(function (a) {
  a.addEventListener('click', function (e) {
    e.preventDefault();
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + a.dataset.video + '?autoplay=1';
    f.title = a.dataset.title;
    f.allow = 'autoplay; fullscreen; encrypted-media; picture-in-picture';
    var box = document.createElement('div');
    box.className = 'video';
    box.appendChild(f);
    a.replaceWith(box);
  });
});
