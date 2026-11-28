def turn_right():
    turn_left()
    turn_left()
    turn_left()
    


while not at_goal():
    if front_is_clear():
        move()
    if front_is_clear() and not right_is_clear():
        turn_left()
    elif is_facing_north() and not wall_in_front():
        turn_left()
    elif is_facing_north() and wall_in_front():
        turn_right()
    elif wall_in_front() and right_is_clear():
        turn_right()
    elif wall_on_right():
        turn_left()
    

    
    
    
################################################################
# WARNING: Do not change this comment.
# Library Code is below.
################################################################
