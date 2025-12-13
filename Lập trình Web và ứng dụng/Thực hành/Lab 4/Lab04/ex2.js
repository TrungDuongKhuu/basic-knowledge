document.addEventListener('DOMContentLoaded', function() {
    var addBtn = document.querySelector('.btn-success');
    var resetBtn = document.querySelector('.btn-outline-primary');
    var table = document.querySelector('table tbody');
    

    function addStudent() {
        var firstname = document.getElementById('firstname').value.trim();
        var lastname = document.getElementById('lastname').value.trim();
        var email = document.getElementById('email').value.trim();

 
        if (!firstname || !lastname || !email) {
            alert('All fields are required!');
            return;
        }


        var newRow = table.insertRow();
        var firstNameCell = newRow.insertCell(0);
        var lastNameCell = newRow.insertCell(1);
        var emailCell = newRow.insertCell(2);
        var deleteCell = newRow.insertCell(3);

 
        firstNameCell.textContent = firstname;
        lastNameCell.textContent = lastname;
        emailCell.textContent = email;
        

        var deleteBtn = document.createElement('button');
        deleteBtn.textContent = 'Delete';
        deleteBtn.className = 'btn btn-danger btn-sm';
        deleteBtn.onclick = function() {
      
            table.deleteRow(newRow.rowIndex - 1);
        };
        
  
        deleteCell.appendChild(deleteBtn);
        
   
        resetForm();
    }
    

    function resetForm() {
        document.getElementById('firstname').value = '';
        document.getElementById('lastname').value = '';
        document.getElementById('email').value = '';
    }

 
    addBtn.addEventListener('click', addStudent);

 
    resetBtn.addEventListener('click', resetForm);
});
