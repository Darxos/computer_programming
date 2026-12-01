def calculate_tickets_value(ticket_type, tickets_resolved, priority_level):
    if ticket_type=='technical':
        if priority_level=='low':
            ticket_price=20
        elif priority_level=='medium':
            ticket_price=35
        elif priority_level=='high':
            ticket_price=55
    elif ticket_type=='billing':
        if priority_level=='low':
            ticket_price=15
        elif priority_level=='medium':
            ticket_price=25
        elif priority_level=='high':
            ticket_price=40
    elif ticket_type=='general':
        if priority_level=='low':
            ticket_price=10
        elif priority_level=='medium':
            ticket_price=18
        elif priority_level=='high':
            ticket_price=28
    return ticket_price*tickets_resolved
def calculate_resolution_efficiency(agent_quarters, baseline_tickets, resolved_tickets):
    expected_tickets=1000 + (agent_quarters * 100)
    ticket_capacity=expected_tickets - baseline_tickets
    efficiency_percent=(resolved_tickets - baseline_tickets) / ticket_capacity * 100
    return efficiency_percent
def determine_performance_level(efficiency_percent):
    if efficiency_percent<50:
        level="Developing Level"
    elif efficiency_percent<60 and efficiency_percent>=50:
        level="Competent Level"
    elif efficiency_percent<70 and efficiency_percent>=60:
        level="Proficient Level"
    elif efficiency_percent<=85 and efficiency_percent>=70:
        level="Advanced Level"
    elif efficiency_percent>85:
        level="Expert Level"
    return level
def calculate_performance_bonus(value, tickets, level_multiplier):
    Base_bonus = value * 0.05 + tickets * 2
    if level_multiplier=="Developing Level":
        level_multipliers=0.5
    elif level_multiplier=="CompetentLevel":
        level_multipliers=1.0
    elif level_multiplier=="Proficient Level":
        level_multipliers=1.2
    elif level_multiplier=="Advanced Level":
        level_multipliers=1.5
    elif level_multiplier=="Expert Level":
        level_multipliers=1.8
    return round(level_multipliers * Base_bonus, 1)

def needs_additional_training(service_weeks, total_tickets, avg_efficiency):
    if service_weeks>= 6 and avg_efficiency < 50:
        return True
    elif total_tickets < 100 and avg_efficiency < 60:
        return True
    elif service_weeks >= 4 and avg_efficiency < 40:
        return True
    else:
        return False
def generate_quality_report(agent_name, ticket_type, tickets, priority_level, agent_quarters, baseline_tickets, resolved_tickets, service_weeks):
    value = calculate_tickets_value(ticket_type, tickets, priority_level)
    efficiency_percent = calculate_resolution_efficiency(agent_quarters, baseline_tickets, resolved_tickets)
    level_multiplier = determine_performance_level(efficiency_percent)
    training = needs_additional_training(service_weeks, tickets, efficiency_percent)
    training_text = "Yes" if training else "No"

    print('========================================')
    print('Quality Report for:', agent_name)
    print('----------------------------------------')
    print("Ticket Type: ",ticket_type)
    print("Tickets Resolved:" ,tickets)
    print("Priority Level: ",priority_level)
    print("Tickets Value: $",value)
    print("Efficiency Analysis:")
    print("  Experience:",agent_quarters," quarters, Baseline: ",baseline_tickets, "Resolved Tickets: ",resolved_tickets)
    print("  Efficiency: ", round(efficiency_percent, 1),"%")
    print("  Performance Level:", level_multiplier)
    print("Performance Bonus: $",calculate_performance_bonus(value, tickets, level_multiplier))
    print("Service Weeks:" ,service_weeks)
    print("Additional Training Needed:", training_text)


print("CUSTOMER SERVICE QUALITY MONITOR")
generate_quality_report("Harper", "technical", 45, "high", 3, 800, 1150, 3)
generate_quality_report("Indigo", "billing", 60, "medium", 5, 900, 1300, 5)
generate_quality_report("Jesse", "general", 30, "low", 8, 850, 950, 7)
