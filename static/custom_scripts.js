console.log("In application");
let drop_down_items = document.querySelectorAll('.container .dropdown .btn-group .dropdown-menu .dropdown-item');
let input_containers = document.querySelectorAll('.file-input-container');
let selectedItem;
let submitButtons = document.querySelectorAll('.file-submit')

console.log(drop_down_items.length);
for(let item = 0; item < drop_down_items.length; item++) {
    drop_down_items[item].addEventListener('click', () => {
        if(selectedItem) selectedItem.classList.add('hide');
        input_containers[item].classList.remove('hide');
        selectedItem = input_containers[item];
    });
}
