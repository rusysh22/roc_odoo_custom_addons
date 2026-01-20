odoo.define('roc_search_filter_company.company_search', function (require) {
    "use strict";

    var session = require('web.session');
    var core = require('web.core');
    var SwitchCompanyMenu = require('web.SwitchCompanyMenu');

    SwitchCompanyMenu.include({
        start: function() {
            var self = this;

            var result = this._super.apply(this, arguments);


            var $searchContainer = $('<div class="navbar-search-field"></div>');
            var $searchInput = $('<input type="text" placeholder="Search Company..." class="form-control company-search-input"/>');

            setTimeout(function() {
                self.$('.dropdown-menu').prepend($searchContainer.append($searchInput));

                $searchInput.on('click focus', function(e) {
                    e.stopPropagation();
                });

                $searchInput.on('input', function() {
                    var searchTerm = $(this).val().toLowerCase();

                    self.$('.dropdown-menu li').each(function() {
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

                $searchInput.on('focus', function() {
                    self.$el.closest('.o_switch_company_menu').addClass('open');
                    self.$el.find('.dropdown-toggle').attr('aria-expanded', 'true');
                });

                self.$('.dropdown-menu').on('click', 'li a[data-company-id]', function(e) {

                    self.$('.dropdown-menu li').removeClass('selected-item');

                    var $clickedLi = $(this).closest('li');
                    $clickedLi.addClass('selected-item');

                    $clickedLi.removeClass('focused-item');
                });

            }, 100);

            // Add keyboard shortcut for opening company switcher
            $(document).on('keydown', function(e) {
                if (e.altKey && e.key.toLowerCase() === 'q') {
                    e.preventDefault();
                    // Toggle the company menu
                    self.$el.find('.dropdown-toggle').click();
                    // Focus the search input if the menu opens
                    setTimeout(function() {
                        $searchInput.focus();
                    }, 150);
                }
            });

            return result;
        }
    });

    return SwitchCompanyMenu;
});