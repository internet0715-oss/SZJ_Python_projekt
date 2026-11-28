from datetime import datetime
import statistics


def SZJ_munkaora(kezdes, vege, szunet):
    start = datetime.strptime(kezdes, '%H:%M')
    end = datetime.strptime(vege, '%H:%M')
    perc = (end - start).total_seconds() / 60
    if perc <= 0 or not 0 <= szunet < perc:
        raise ValueError('Érvénytelen munkaidő vagy szünet. Csak napon belüli műszak rögzíthető.')
    return (perc - szunet) / 60


def SZJ_statisztika(orak):
    return (statistics.mean(orak), statistics.median(orak), statistics.pstdev(orak)) if orak else (0, 0, 0)
