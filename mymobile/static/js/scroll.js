(function ($) {

    function scroller() {
        var scroll = $('div.scroll');

        if (!scroll.length) {
            return;
        }

        var height = scroll.height();
        var topAdj = -height - 100;

        scroll.animate(
            {
                top: topAdj
            },
            10000,
            'linear',
            function () {
                scroll.css('top', 0);
                scroller();
            }
        );
    }

    $(document).ready(function () {
        scroller();
    });

})(jQuery);