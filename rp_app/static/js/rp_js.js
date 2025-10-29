$(document).ready(function(){
	var drop_down = $('.drop_down');
	var drop_down_menu = $('.dropdownMenu');
	var ddb = $('.dropdownbutton');
	ddb.text('Latest');
	drop_down.click(function(){
		drop_down_menu.toggleClass('hidden');
	});
	

	function getUrlParameter(name) {
	    name = name.replace(/[\[\]]/g, '\\$&'); 
	    var regex = new RegExp('[?&]' + name + '=([^&#]*)');
	    var results = regex.exec(window.location.href);
	    return results === null ? '' : decodeURIComponent(results[1].replace(/\+/g, ' '));
	}
		var filter_list = $('.filter_list');
	    check_hidden = filter_list.children().each(function () {
		      if ($(this).hasClass('hidden')) {
		        $(this).removeClass('hidden');
		      }
		    });
	
	var query = getUrlParameter('query');
	if (query == 'Oldest'){filter_list; ddb.text('Oldest'); $('.oldest').addClass('hidden');}
	else if(query == ''){filter_list; ddb.text('Latest'); $('.latest').addClass('hidden');}
	else if(query == 'Latest'){filter_list; ddb.text('Latest'); $('.latest').addClass('hidden');}
	else if(query == 'Instagram'){filter_list; ddb.text('Instagram'); $('.instagram').addClass('hidden');}
	else if(query == 'Facebook'){filter_list; ddb.text('Facebook'); $('.facebook').addClass('hidden');}
	else if(query == 'Bank'){filter_list; ddb.text('Bank'); $('.bank').addClass('hidden');}
	else if(query == 'Other'){filter_list; ddb.text('Other'); $('.other').addClass('hidden');}
	else if(query == 'Paypal'){filter_list; ddb.text('Paypal'); $('.paypal').addClass('hidden');}
	
	

	
	
//End Ready	
});