function validateForm(){

    let instance=document.getElementById("instance").value.trim();
    let dbname=document.getElementById("dbname").value.trim();
    let uname=document.getElementById("uname").value.trim();
    let password=document.getElementById("password").value.trim();

    let xmlFile=document.getElementById("xmlpath").files[0];

    let date=document.getElementById("date").value;
    let datetime=document.getElementById("datetime").value;

    const completeDay=document.getElementById("complete_day");

    if(!instance||!dbname||!uname||!password||!xmlFile){
        alert("All fields are required.");
        return false;
    }

    if(!/^[A-Za-z0-9_.\\-]+$/.test(instance)){
        alert("Invalid SQL Instance.");
        return false;
    }

    if(!/^[A-Za-z0-9_]+$/.test(dbname)){
        alert("Invalid Database Name.");
        return false;
    }

    if(uname.length<2){
        alert("Username must be at least 2 characters.");
        return false;
    }

    if(password.length<1){
        alert("Password is required.");
        return false;
    }

    if(!xmlFile.name.toLowerCase().endsWith(".xml")){
        alert("Please select a valid XML file.");
        return false;
    }

    if(xmlFile.size===0){
        alert("Selected XML file is empty.");
        return false;
    }

    if(completeDay.checked){
        if(!date){
            alert("Please select a date.");
            return false;
        }
    }
    else{
        if(!datetime){
            alert("Please select date and time.");
            return false;
        }
    }

    return true;
}

document.addEventListener("DOMContentLoaded",function(){

    const checkbox=document.getElementById("complete_day");
    const dateGroup=document.getElementById("dateGroup");
    const datetimeGroup=document.getElementById("datetimeGroup");
    const dateInput=document.getElementById("date");
    const datetimeInput=document.getElementById("datetime");

    if(!checkbox||!dateGroup||!datetimeGroup||!dateInput||!datetimeInput){
        return;
    }

    function toggleInputs(){

        if(checkbox.checked){
            dateGroup.style.display="block";
            datetimeGroup.style.display="none";
            datetimeInput.value="";
        }
        else{
            dateGroup.style.display="none";
            datetimeGroup.style.display="block";
            dateInput.value="";
        }
    }

    checkbox.addEventListener("change",toggleInputs);

    toggleInputs();
});