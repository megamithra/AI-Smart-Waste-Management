def get_priority(fill_level, traffic):

    if fill_level >= 90:
        return "🔴 High"

    elif fill_level >= 70 and traffic == "Low":
        return "🟠 High"

    elif fill_level >= 70:
        return "🟡 Medium"

    elif fill_level >= 40:
        return "🟢 Medium"

    else:
        return "⚪ Low"