def calculate_degree(total_power: float) -> int | None:
    """Calculate degree from power. Because there's a power curve associated with this, and only 100 possible outcomes, this has been coded as the if-else statement from hell. You're welcome."""
    if total_power < 2000:
        return 1

    if total_power >= 200000:
        return 100
    elif total_power >= 192120:
        return 99
    elif total_power >= 187764:
        return 98
    elif total_power >= 183473:
        return 97
    elif total_power >= 179248:
        return 96
    elif total_power >= 175088:
        return 95
    elif total_power >= 170992:
        return 94
    elif total_power >= 166960:
        return 93
    elif total_power >= 162991:
        return 92
    elif total_power >= 159085:
        return 91
    elif total_power >= 155241:
        return 90
    elif total_power >= 151458:
        return 89
    elif total_power >= 147737:
        return 88
    elif total_power >= 144077:
        return 87
    elif total_power >= 140477:
        return 86
    elif total_power >= 137409:
        return 85
    elif total_power >= 133456:
        return 84
    elif total_power >= 130034:
        return 83
    elif total_power >= 126670:
        return 82
    elif total_power >= 126670:
        return 81
    elif total_power >= 123363:
        return 80
    elif total_power >= 120114:
        return 79
    elif total_power >= 116922:
        return 78
    elif total_power >= 113786:
        return 77
    elif total_power >= 110706:
        return 76
    elif total_power >= 104711:
        return 75
    elif total_power >= 101795:
        return 74
    elif total_power >= 98932:
        return 73
    elif total_power >= 96123:
        return 72
    elif total_power >= 93367:
        return 71
    elif total_power >= 90663:
        return 70
    elif total_power >= 88011:
        return 69
    elif total_power >= 85410:
        return 68
    elif total_power >= 82860:
        return 67
    elif total_power >= 80360:
        return 66
    elif total_power >= 77909:
        return 65
    elif total_power >= 75508:
        return 64
    elif total_power >= 73156:
        return 63
    elif total_power >= 70852:
        return 62
    elif total_power >= 68596:
        return 61
    elif total_power >= 66387:
        return 60
    elif total_power >= 64225:
        return 59
    elif total_power >= 62109:
        return 58
    elif total_power >= 60038:
        return 57
    elif total_power >= 58013:
        return 56
    elif total_power >= 56033:
        return 55
    elif total_power >= 54097:
        return 54
    elif total_power >= 52205:
        return 53
    elif total_power >= 50356:
        return 52
    elif total_power >= 48550:
        return 51
    elif total_power >= 46786:
        return 50
    elif total_power >= 45063:
        return 49
    elif total_power >= 43382:
        return 48
    elif total_power >= 41742:
        return 47
    elif total_power >= 40142:
        return 46
    elif total_power >= 38582:
        return 45
    elif total_power >= 37061:
        return 44
    elif total_power >= 35579:
        return 43
    elif total_power >= 34135:
        return 42
    elif total_power >= 32728:
        return 41
    elif total_power >= 31359:
        return 40
    elif total_power >= 30027:
        return 39
    elif total_power >= 28731:
        return 38
    elif total_power >= 27471:
        return 37
    elif total_power >= 26246:
        return 36
    elif total_power >= 25056:
        return 35
    elif total_power >= 23900:
        return 34
    elif total_power >= 22777:
        return 33
    elif total_power >= 21688:
        return 32
    elif total_power >= 20632:
        return 31
    elif total_power >= 19608:
        return 30
    elif total_power >= 18616:
        return 29
    elif total_power >= 17655:
        return 28
    elif total_power >= 16725:
        return 27
    elif total_power >= 15825:
        return 26
    elif total_power >= 14954:
        return 25
    elif total_power >= 14113:
        return 24
    elif total_power >= 13301:
        return 23
    elif total_power >= 12517:
        return 22
    elif total_power >= 11761:
        return 21
    elif total_power >= 11032:
        return 20
    elif total_power >= 10330:
        return 19
    elif total_power >= 9654:
        return 18
    elif total_power >= 9003:
        return 17
    elif total_power >= 8378:
        return 16
    elif total_power >= 7778:
        return 15
    elif total_power >= 7202:
        return 14
    elif total_power >= 6650:
        return 13
    elif total_power >= 6121:
        return 12
    elif total_power >= 5615:
        return 11
    elif total_power >= 5131:
        return 10
    elif total_power >= 4668:
        return 9
    elif total_power >= 4227:
        return 8
    elif total_power >= 3807:
        return 7
    elif total_power >= 3407:
        return 6
    elif total_power >= 3027:
        return 5
    elif total_power >= 2666:
        return 4
    elif total_power >= 2324:
        return 3
    elif total_power >= 2000:
        return 2
