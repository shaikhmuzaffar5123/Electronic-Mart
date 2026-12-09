
/* UItoTop jQuery Plugin */
(function ($) {
    $.fn.UItoTop = function (options) {

        var defaults = {
            text: 'To Top',
            min: 200,
            inDelay: 600,
            outDelay: 400,
            containerID: 'toTop',
            containerHoverID: 'toTopHover',
            scrollSpeed: 1000,
            easingType: 'linear'
        };

        var settings = $.extend(defaults, options);
        var containerIDhash = '#' + settings.containerID;
        var containerHoverIDhash = '#' + settings.containerHoverID;

        $('body').append(
            '<a href="#" id="' + settings.containerID + '">' +
            settings.text + '</a>'
        );

        $(containerIDhash)
            .hide()
            .on('click.UItoTop', function () {
                $('html, body').animate(
                    { scrollTop: 0 },
                    settings.scrollSpeed,
                    settings.easingType
                );
                return false;
            });

        $(window).on('scroll.UItoTop', function () {
            var sd = $(window).scrollTop();

            if (sd > settings.min) {
                $(containerIDhash).stop(true, true).fadeIn(settings.inDelay);
            } else {
                $(containerIDhash).stop(true, true).fadeOut(settings.outDelay);
            }
        });

        return this;
    };
})(jQuery);
