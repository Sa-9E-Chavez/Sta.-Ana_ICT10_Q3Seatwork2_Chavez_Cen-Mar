from pyscript import display, document

def intrams_checker(e):
    document.getElementById('output').innerHTML = ' '
    document.getElementById('image').innerHTML = ' '

    registration_element = document.querySelector('input[name="registration"]:checked')
    clearance_element = document.querySelector('input[name="clearance"]:checked')

    # Check if nothing was selected
    if registration_element is None or clearance_element is None:
        display("Please select both registration and clearance options before proceeding.", target="output")
        return

# values
    registration = document.querySelector('input[name="registration"]:checked').value
    clearance = document.querySelector('input[name="clearance"]:checked').value
    grade_level = int(document.getElementById('level').value)
    section = document.getElementById('section').value

# Requirements for Intrams Eligibility
    if clearance != 'cleared' and registration != 'registered':
        display(f'Not eligible: student is not registered and not medically cleared for Intrams. Ask your PE teacher regarding the online registraton, and go to the clinic and secure your clearance.', target='output')
    elif registration != 'registered':
        display(f'Not eligible: student is not registered for Intrams. Ask your PE teacher regarding the online registraton.', target='output')
    elif clearance != 'cleared':
        display(f'Not eligible: medical clearance required. Go to the clinic and secure your clearance.', target='output')
    elif section == 'emerald' and (grade_level == 7 or grade_level == 10):
        display(f'Congratulations! You are part of the Green Hornets', target='output')
        document.getElementById("image").innerHTML = '<img src="green_hornets.jpg", alt="Green Hornets Logo", width="200">'
    elif section == 'ruby' and (grade_level == 7 or grade_level == 10):
        display(f'Congratulations! You are part of the Yellow Tigers', target='output')
        document.getElementById("image").innerHTML = '<img src="yellow_tigers.jpg", alt="Yellow Tigers Logo", width="200">'
    elif section == 'emerald' and (grade_level == 8 or grade_level == 9):
        display(f'Congratulations! You are part of the Red Bulldogs', target='output')
        document.getElementById("image").innerHTML = '<img src="red_bulldogs.jpg", alt="Red Bulldogs Logo", width="200">'
    elif section == 'ruby' and (grade_level == 8 or grade_level == 9):
        display(f'Congratulations! You are part of the Blue Bears', target='output')
        document.getElementById("image").innerHTML = '<img src="blue_bears.jpg", alt="Blue Bears Logo", width="200">'