import click
import math

# BTD 6 Paragon Sacrafice Requirements
# Each Tier 5 tower will contribute 6,000 power (for a maximum of 50,000 power), 10,000 power if pre-39.0. Excludes the first three Tier 5 towers.
# Each non-Tier 5 tower upgrade tier will contribute 100 power (for a maximum of 10,000 power).
# Every $(Paragon Price/20,000) spent on sacrificed towers or $(Paragon Price*1.05/20,000) manually invested cash will contribute 1 power (for a maximum of 60,000 power, 10,000 if pre-39.0). If pre-39.0, every $25 spent per 1 power, up to $250,000. Excludes the three cheapest tier-5 towers.
# Every 180 pops or $45 of bonus income achieved by towers will contribute 1 power (for a maximum of 90,000 power). Includes the first three tier-5 towers.
# Each Paragon Power Totem from Geraldo's Shop contributes 2,000 power (no limit)

@click.command()
@click.argument("NUM_T5s", type=int, nargs=1)
@click.argument("NUM_T4_TOWERS", type=int, nargs=1)
@click.argument("PARAGON_PRICE", type=int, nargs=1)
@click.argument("NUM_POPS", type=int, nargs=1)
@click.argument("NUM_TOTEMS", type=int, nargs=1)
def calc_power(num_t5s: int, num_t4_towers: int, paragon_price: int, num_pops: int, num_totems: int):
    """
    Calculates the power of a given paragon based on factors of the game
    https://bloons.fandom.com/wiki/Paragons#Sacrifice_Recommendations
    """


    t5_power = num_t5s * 6000
    t4_tower_power = num_t4_towers * 600 # Each tower is assumed to be a 4-2-0 split, and each upgrade provides 100 power
    price_power = (paragon_price * 1.05) / 20000
    pops_power = num_pops / 180
    totem_power = num_totems * 2000

    # Limits
    if t5_power > 50000:
        t5_power = 50000

    if t4_tower_power > 10000:
        t4_tower_power = 10000

    if price_power > 60000:
        price_power = 60000

    if pops_power > 90000:
        pops_power = 90000

    total_power = t5_power + t4_tower_power + price_power + pops_power + totem_power

    # Calculate degrees
    if total_power >= 200000:
        degree = 100
    elif total_power >= 192120:
        degree = 99
    elif total_power >= 187764:
        degree = 98
    elif total_power >= 183473:
        degree = 97
    elif total_power >= 179248:
        degree = 96
    elif total_power >= 175088:
        degree = 95
    elif total_power >= 170992:
        degree = 94
    elif total_power >= 166960:
        degree = 93
    elif total_power >= 162991:
        degree = 92
    elif total_power >= 159085:
        degree = 91
    elif total_power >= 155241:
        degree = 90
    elif total_power >= 151458:
        degree = 89
    elif total_power >= 147737:
        degree = 88
    elif total_power >= 144077:
        degree = 87
    elif total_power >= 140477:
        degree = 86
    elif total_power >= 137409:
        degree = 85
    elif total_power >= 133456:
        degree = 84
    elif total_power >= 130034:
        degree = 83
    elif total_power >= 126670:
        degree = 82
    elif total_power >= 126670:
        degree = 81
    elif total_power >= 123363:
        degree = 80
    elif total_power >= 120114:
        degree = 79
    elif total_power >= 116922:
        degree = 78
    elif total_power >= 113786:
        degree = 77
    elif total_power >= 110706:
        degree = 76
    elif total_power >= 104711:
        degree = 75
    elif total_power >= 101795:
        degree = 74
    elif total_power >= 98932:
        degree = 73
    elif total_power >= 96123:
        degree = 72
    elif total_power >= 93367:
        degree = 71
    elif total_power >= 90663:
        degree = 70
    elif total_power >= 88011:
        degree = 69
    elif total_power >= 85410:
        degree = 68
    elif total_power >= 82860:
        degree = 67
    elif total_power >= 80360:
        degree = 66
    elif total_power >= 77909:
        degree = 65
    elif total_power >= 75508:
        degree = 64
    elif total_power >= 73156:
        degree = 63
    elif total_power >= 70852:
        degree = 62
    elif total_power >= 68596:
        degree = 61
    elif total_power >= 66387:
        degree = 60
    elif total_power >= 64225:
        degree = 59
    elif total_power >= 62109:
        degree = 58
    elif total_power >= 60038:
        degree = 57
    elif total_power >= 58013:
        degree = 56
    elif total_power >= 56033:
        degree = 55
    elif total_power >= 54097:
        degree = 54
    elif total_power >= 52205:
        degree = 53
    elif total_power >= 50356:
        degree = 52
    elif total_power >= 48550:
        degree = 51
    elif total_power >= 46786:
        degree = 50
    elif total_power >= 45063:
        degree = 49
    elif total_power >= 43382:
        degree = 48
    elif total_power >= 41742:
        degree = 47
    elif total_power >= 40142:
        degree = 46
    elif total_power >= 38582:
        degree = 45
    elif total_power >= 37061:
        degree = 44
    elif total_power >= 35579:
        degree = 43
    elif total_power >= 34135:
        degree = 42
    elif total_power >= 32728:
        degree = 41
    elif total_power >= 31359:
        degree = 40
    elif total_power >= 30027:
        degree = 39
    elif total_power >= 28731:
        degree = 38
    elif total_power >= 27471:
        degree = 37
    elif total_power >= 26246:
        degree = 36
    elif total_power >= 25056:
        degree = 35
    elif total_power >= 23900:
        degree = 34
    elif total_power >= 22777:
        degree = 33
    elif total_power >= 21688:
        degree = 32
    elif total_power >= 20632:
        degree = 31
    elif total_power >= 19608:
        degree = 30
    elif total_power >= 18616:
        degree = 29
    elif total_power >= 17655:
        degree = 28
    elif total_power >= 16725:
        degree = 27
    elif total_power >= 15825:
        degree = 26
    elif total_power >= 14954:
        degree = 25
    elif total_power >= 14113:
        degree = 24
    elif total_power >= 13301:
        degree = 23
    elif total_power >= 12517:
        degree = 22
    elif total_power >= 11761:
        degree = 21
    elif total_power >= 11032:
        degree = 20
    elif total_power >= 10330:
        degree = 19
    elif total_power >= 9654:
        degree = 18
    elif total_power >= 9003:
        degree = 17
    elif total_power >= 8378:
        degree = 16
    elif total_power >= 7778:
        degree = 15
    elif total_power >= 7202:
        degree = 14
    elif total_power >= 6650:
        degree = 13
    elif total_power >= 6121:
        degree = 12
    elif total_power >= 5615:
        degree = 11
    elif total_power >= 5131:
        degree = 10
    elif total_power >= 4668:
        degree = 9
    elif total_power >= 4227:
        degree = 8
    elif total_power >= 3807:
        degree = 7
    elif total_power >= 3407:
        degree = 6
    elif total_power >= 3027:
        degree = 5
    elif total_power >= 2666:
        degree = 4
    elif total_power >= 2324:
        degree = 3
    elif total_power >= 2000:
        degree = 2
    else:
        degree = 1


    # Number of totems needed to get degree 100
    needed_totems = (200000 - total_power) / 2000


    click.echo(f"Settings:")
    click.echo(f"t5_power: {math.floor(t5_power)}")
    click.echo(f"t4_tower_power: {math.floor(t4_tower_power)}")
    click.echo(f"price_power: {math.floor(price_power)}")
    click.echo(f"pops_power: {math.floor(pops_power)}")
    click.echo(f"totem_power: {math.floor(totem_power)}")

    click.echo(f"Total Power: {math.floor(total_power)}")
    click.echo(f"Current Degree: {degree}")
    if degree < 100:
        click.echo(f"Totems needed for Degree 100: {math.ceil(needed_totems)}")
