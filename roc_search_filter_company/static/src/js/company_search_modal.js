odoo.define('roc_search_filter_company.company_search', function (require) {
    "use strict";

    var session = require('web.session');
    var core = require('web.core');
    var SwitchCompanyMenu = require('web.SwitchCompanyMenu');

    SwitchCompanyMenu.include({
        start: function () {
            var self = this;

            var result = this._super.apply(this, arguments);


            var $searchContainer = $('<div class="navbar-search-field"></div>');
            var $searchInput = $('<input type="text" placeholder="Search Company..." class="form-control company-search-input"/>');

            setTimeout(function () {
                self.$('.dropdown-menu').prepend($searchContainer.append($searchInput));

                $searchInput.on('click focus', function (e) {
                    e.stopPropagation();
                });

                $searchInput.on('input', function () {
                    var searchTerm = $(this).val().toLowerCase();

                    self.$('.dropdown-menu li').each(function () {
                        var $li = $(this);
                        var $link = $li.find('a');

                        if ($li.hasClass('bg-info') || $li.find('input').length > 0) {
                            return true;
                        }

                        var companyNameText = $link.clone().children().remove().end().text().trim().toLowerCase();

                        if (companyNameText.indexOf(searchTerm) !== -1) {
                            $li.show();
                        } else {
                            $li.hide();
                        }
                    });
                });

                $searchInput.on('focus', function () {
                    self.$el.closest('.o_switch_company_menu').addClass('open');
                    self.$el.find('.dropdown-toggle').attr('aria-expanded', 'true');
                });

                self.$('.dropdown-menu').on('click', 'li a[data-company-id]', function (e) {

                    self.$('.dropdown-menu li').removeClass('selected-item');

                    var $clickedLi = $(this).closest('li');
                    $clickedLi.addClass('selected-item');

                    $clickedLi.removeClass('focused-item');
                });

                // --- Visual Hint Implementation ---
                // --- Visual Hint Implementation ---
                // Dictionary of shortcuts
                var shortcuts = [
                    {
                        id: 'company',
                        selector: '.o_switch_company_menu .dropdown-toggle',
                        fallbackSelector: '.o_switch_company_menu',
                        hint: 'Alt + Q',
                        key: 'q'
                    },
                    {
                        id: 'app_drawer',
                        selector: '.app-drawer-icon-open',
                        hint: 'Alt + W',
                        key: 'w'
                    }
                ];

                function getTarget($item) {
                    var $target = $($item.selector);
                    if ($target.length === 0 && $item.fallbackSelector) {
                        $target = $($item.fallbackSelector).find('.dropdown-toggle');
                        if ($target.length === 0) {
                            $target = $($item.fallbackSelector);
                        }
                    }
                    return $target;
                }

                function showHints() {
                    shortcuts.forEach(function (item) {
                        var $target = getTarget(item);
                        // Check if target exists
                        if ($target.length > 0) {
                            var show = true;
                            if (item.id === 'company') {
                                if ($target.closest('.o_switch_company_menu').hasClass('open')) show = false;
                            }

                            if (show) {
                                var hintId = 'hint-' + item.id;
                                var $hint = $('#' + hintId);
                                if ($hint.length === 0) {
                                    $hint = $('<div id="' + hintId + '" class="shortcut-hint" style="display:none; position:absolute; z-index: 1050; background-color: #8d8cb8; color: white; padding: 2px 5px; font-weight: bold; font-size: 12px; line-height: 1.2; border: 1px solid white; box-shadow: 0 0 5px rgba(0,0,0,0.5); pointer-events: none;">' + item.hint + '</div>');
                                    $('body').append($hint);
                                }

                                var offset = $target.offset();
                                var width = $target.outerWidth();
                                var height = $target.outerHeight();

                                if (offset) {
                                    $hint.css({
                                        top: offset.top + (height / 2) - ($hint.outerHeight() / 2),
                                        left: offset.left + (width / 2) - ($hint.outerWidth() / 2)
                                    });
                                    $hint.show();
                                }
                            }
                        }
                    });
                }

                function hideHints() {
                    $('.shortcut-hint').hide();
                }

                $(document).on('keydown.show_hints', function (e) {
                    if (e.key === 'Alt') {
                        showHints();
                    }
                });

                $(document).on('keyup.hide_hints', function (e) {
                    if (e.key === 'Alt') {
                        hideHints();
                    }
                });

                $(window).on('blur.hide_hints click.hide_hints', function () {
                    hideHints();
                });

            }, 100);

            // Universal Shortcut Handler
            $(document).on('keydown.universal_shortcuts', function (e) {
                if (e.altKey) {
                    var key = e.key.toLowerCase();

                    if (key === 'q') {
                        e.preventDefault();
                        var $dropdown = self.$el.closest('.o_switch_company_menu');
                        if ($dropdown.length === 0) $dropdown = self.$el;

                        if ($dropdown.hasClass('open')) {
                            self.$el.find('.dropdown-toggle').click();
                            $('.shortcut-hint').hide();
                        } else {
                            self.$el.find('.dropdown-toggle').click();
                            setTimeout(function () { $searchInput.focus(); }, 150);
                        }
                    }
                    else if (key === 'w') {
                        e.preventDefault();
                        $('.app-drawer-icon-open').click();
                        $('.shortcut-hint').hide();
                    }
                }
            });



            return result;
        }
    });

    return SwitchCompanyMenu;
});