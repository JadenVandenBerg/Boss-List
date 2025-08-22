import json
import pandas as pd
import re

file = "youtube_videos.json"
data = None
with open(file, 'r') as f:
    data = json.load(f)

print("Egg Grenared\n")
video_stats = data

def remove_hashtags(input_string):
    result_string = re.sub(r'\#\w+', '', input_string)
    return result_string

sorted_vids = sorted(video_stats, key=lambda item: int(item["statistics"]["viewCount"]), reverse=True)

stats = []

gamesList = dict()

def isGameInList(game):
    for item in gamesList:
        if item == game:
            return True
    return False

def parseTitle(title):
    hyphen_index = title.find('-')
    if hyphen_index == -1:
        return title
    else:
        return title[:hyphen_index-1]

def parseVidTitle(title):
    hyphen_index = title.find('-')
    if hyphen_index == -1:
        return title
    else:
        return title[hyphen_index+2:]

def parseDuration(data):
    time_str = data[2:]
    
    minutes = 0
    seconds = 0
    
    m_pos = time_str.find('M')
    s_pos = time_str.find('S')
    
    if m_pos != -1:
        minutes = int(time_str[:m_pos])
    
    if s_pos != -1:
        if m_pos != -1:
            seconds = int(time_str[m_pos + 1:s_pos])
        else:
            seconds = int(time_str[:s_pos])
            
    total_seconds = (minutes * 60) + seconds
    
    return total_seconds

for vid in sorted_vids:
    if vid["snippet"].get("title") is not None:
        title = remove_hashtags(vid["snippet"]["title"])
    else:
        continue

    gameName = parseTitle(title)
    boss = parseVidTitle(title)
    if isGameInList(gameName):
        gamesList[gameName][boss] = dict()
    else:
        gamesList[gameName] = dict()
        gamesList[gameName][boss] = dict()
        
    views = int(vid["statistics"]["viewCount"])
    likes = int(vid["statistics"]["likeCount"])
    comments = int(vid["statistics"]["commentCount"])
    duration = str(vid["contentDetails"]["duration"])
    duration = parseDuration(duration)

    gamesList[gameName][boss]["views"] = views
    gamesList[gameName][boss]["likes"] = likes
    gamesList[gameName][boss]["comments"] = comments
    gamesList[gameName][boss]["duration"] = duration
    
    stats.append([title, views, likes, comments])

# CSV file name
import csv
csv_file = 'games_list.csv'

# Column names
fields = ['Boss', 'Views', 'Likes', 'Comments', 'Duration']

# Writing to CSV
file_name = "stats.html"

html_content = """
<!DOCTYPE html>
<html lang="en">
<link rel="stylesheet" href="style.css">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>YT Stats</title>
</head>
<body>
"""

for game in gamesList.items():
    html_content += f"""
    <table>
    <tr>
    <td colspan="6">{game[0]}</td>
    </tr>
    <tr>
    """
    
    html_content += f"""
    <td>Position</td><td>Boss</td><td>Views</td><td>Likes</td><td>Comments</td><td>Duration</td>
    """

    html_content += """
    </tr>
    """

    counter = 1
    for boss, stats in game[1].items():
        html_content += f"""
        <tr>
        <td>{counter}<td>{boss}</td><td>{stats['views']}</td><td>{stats['likes']}</td><td>{stats['comments']}</td><td>{stats['duration']}</td>
        </tr>
        """
        counter += 1

html_content += """
</div>
</table>
</body>
</html>
"""

# Write the HTML content to the file
with open(file_name, "w") as file:
    file.write(html_content)

def calcTotalGameStats():
    totalGameStats = dict()
    for game, stats in gamesList.items():
        totalGameStats[game] = dict()
        totalGameStats[game]["views"] = 0
        totalGameStats[game]["likes"] = 0
        totalGameStats[game]["comments"] = 0
        totalGameStats[game]["length"] = 0
        totalGameStats[game]["numGames"] = 0

        totalGameStats[game]["worstBoss"] = 100000
        for key in stats.keys():
            totalGameStats[game]["views"] += stats[key]["views"]
            totalGameStats[game]["likes"] += stats[key]["likes"]
            totalGameStats[game]["comments"] += stats[key]["comments"]
            totalGameStats[game]["length"] += stats[key]["duration"]
            totalGameStats[game]["numGames"] += 1

            if stats[key]["views"] < totalGameStats[game]["worstBoss"]:
                totalGameStats[game]["worstBoss"] = stats[key]["views"]

        vpg = totalGameStats[game]["views"] / totalGameStats[game]["numGames"]
        lpg = totalGameStats[game]["length"] / totalGameStats[game]["numGames"]

        totalGameStats[game]["vpg"] = vpg
        totalGameStats[game]["lpg"] = lpg
    return dict(sorted(totalGameStats.items(), key=lambda item: item[1]["views"], reverse=True))

from datetime import date
import os
file_name = """C:/Users/Jaden/Downloads/Random Projects 2/Boss List/LBs/leaderboards""" + str(date.today()) + ".html"

html_content = """
<!DOCTYPE html>
<html lang="en">
<link rel="stylesheet" href="style.css">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>YT Leaderboards</title>
    <style id="styler">
    .views {
    display: show;
    }
    .likes {
    display: none;
    }
    .comments {
    display: none;
    }
    .length {
    display: none;
    }
    .numBosses {
    display: none;
    }
    .vpg {
    display: none;
    }
    .lpg {
    display: none;
    }
    .worstBoss {
                display: none;
                }
    </style>
    <script>
        function reorder() {
            const selectElement = document.getElementById('order-by');
            const selectedValue = selectElement.value;

            if (selectedValue == "views") {
                document.getElementById("styler").innerHTML = `
                .views {
                display: show;
                }
                .likes {
                display: none;
                }
                .comments {
                display: none;
                }
                .length {
                display: none;
                }
                .numBosses {
                display: none;
                }
                .vpg {
                display: none;
                }
                .lpg {
                display: none;
                }
                .worstBoss {
                display: none;
                }
                `;
            }
            else if (selectedValue == "likes") {
                document.getElementById("styler").innerHTML = `
                .views {
                display: none;
                }
                .likes {
                display: show;
                }
                .comments {
                display: none;
                }
                .length {
                display: none;
                }
                .numBosses {
                display: none;
                }
                .vpg {
                display: none;
                }
                .lpg {
                display: none;
                }
                .worstBoss {
                display: none;
                }
                `;
            }
            else if (selectedValue == "comments") {
                document.getElementById("styler").innerHTML = `
                .views {
                display: none;
                }
                .likes {
                display: none;
                }
                .comments {
                display: show;
                }
                .length {
                display: none;
                }
                .numBosses {
                display: none;
                }
                .vpg {
                display: none;
                }
                .lpg {
                display: none;
                }
                .worstBoss {
                display: none;
                }
                `;
            }
            else if (selectedValue == "length") {
                document.getElementById("styler").innerHTML = `
                .views {
                display: none;
                }
                .likes {
                display: none;
                }
                .comments {
                display: none;
                }
                .length {
                display: show;
                }
                .numBosses {
                display: none;
                }
                .vpg {
                display: none;
                }
                .lpg {
                display: none;
                }
                .worstBoss {
                display: none;
                }
                `;
            }
            else if (selectedValue == "numBosses") {
                document.getElementById("styler").innerHTML = `
                .views {
                display: none;
                }
                .likes {
                display: none;
                }
                .comments {
                display: none;
                }
                .length {
                display: none;
                }
                .numBosses {
                display: show;
                }
                .vpg {
                display: none;
                }
                .lpg {
                display: none;
                }
                .worstBoss {
                display: none;
                }
                `;
            }
            else if (selectedValue == "vpg") {
                document.getElementById("styler").innerHTML = `
                .views {
                display: none;
                }
                .likes {
                display: none;
                }
                .comments {
                display: none;
                }
                .length {
                display: none;
                }
                .numBosses {
                display: none;
                }
                .vpg {
                display: show;
                }
                .lpg {
                display: none;
                }
                .worstBoss {
                display: none;
                }
                `;
            }
            else if (selectedValue == "lpg") {
                document.getElementById("styler").innerHTML = `
                .views {
                display: none;
                }
                .likes {
                display: none;
                }
                .comments {
                display: none;
                }
                .length {
                display: none;
                }
                .numBosses {
                display: none;
                }
                .vpg {
                display: none;
                }
                .lpg {
                display: show;
                }
                .worstBoss {
                display: none;
                }
                `;
            }
            else if (selectedValue == "worstBoss") {
                document.getElementById("styler").innerHTML = `
                .views {
                display: none;
                }
                .likes {
                display: none;
                }
                .comments {
                display: none;
                }
                .length {
                display: none;
                }
                .numBosses {
                display: none;
                }
                .vpg {
                display: none;
                }
                .lpg {
                display: none;
                }
                .worstBoss {
                display: show;
                }
                `;
            }
        }
    </script>
</head>
<body>
"""

def convert_seconds(seconds):
    seconds = round(seconds)
    
    # Calculate hours, minutes, and remaining seconds
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    remaining_seconds = seconds % 60
    
    # Construct the result string conditionally
    result_parts = []
    if hours > 0:
        result_parts.append(f"{hours}h")
    if minutes > 0:
        result_parts.append(f"{minutes}m")
    if remaining_seconds > 0 or not result_parts:
        result_parts.append(f"{remaining_seconds}s")
    
    # Join the parts with spaces
    result = " ".join(result_parts)
    return result

lb = calcTotalGameStats()

monday = False

JSONdict = {}

def update(theClass, html_content, theLB):
    if theClass == "vpg":
        for key in theLB.keys():
            JSONdict[key] = theLB[key]

    if theClass == "vpg" and monday:
        html_content += f"""
        <table  class="{theClass}">
            <tr>
                <td>Position</td><td>Game</td><td>+/-</td><td>Views Per Boss</td><td>Views</td><td>Likes</td><td>Comments</td><td>Length</td><td>Num Bosses</td><td>Average Length</td><td>Worst Boss Views</td>
            </tr>
        """
    else:
        html_content += f"""
        <table  class="{theClass}">
            <tr>
                <td>Position</td><td>Game</td><td>Views Per Boss</td><td>Views</td><td>Likes</td><td>Comments</td><td>Length</td><td>Num Bosses</td><td>Average Length</td><td>Worst Boss Views</td>
            </tr>
        """
    counter = 1
    for game in theLB.items():
        if theClass == "vpg" and monday:
            html_content += f"""
            <tr>
                <td>{counter}</td><td>{game[0]}</td><td></td><td>{game[1]["vpg"]:.2f}</td><td>{game[1]["views"]}</td><td>{game[1]["likes"]}</td><td>{game[1]["comments"]}</td><td>{convert_seconds(game[1]["length"])}</td><td>{game[1]["numGames"]}</td><td>{convert_seconds(game[1]["length"] / game[1]["numGames"])}</td><td>{game[1]["worstBoss"]}</td>
            </tr>
            """
        else:
            html_content += f"""
            <tr>
                <td>{counter}</td><td>{game[0]}</td><td>{game[1]["vpg"]:.2f}</td><td>{game[1]["views"]}</td><td>{game[1]["likes"]}</td><td>{game[1]["comments"]}</td><td>{convert_seconds(game[1]["length"])}</td><td>{game[1]["numGames"]}</td></td><td>{convert_seconds(game[1]["length"] / game[1]["numGames"])}</td><td>{game[1]["worstBoss"]}</td>
            </tr>
            """
        counter += 1

    html_content += """
    </table>
    """
    return html_content

html_content = update("views", html_content, lb)

lb = dict(sorted(lb.items(), key=lambda item: item[1]["likes"], reverse=True))
html_content = update("likes", html_content, lb)

lb = dict(sorted(lb.items(), key=lambda item: item[1]["comments"], reverse=True))
html_content = update("comments", html_content, lb)

lb = dict(sorted(lb.items(), key=lambda item: item[1]["length"], reverse=True))
html_content = update("length", html_content, lb)

lb = dict(sorted(lb.items(), key=lambda item: item[1]["numGames"], reverse=True))
html_content = update("numBosses", html_content, lb)

lb = dict(sorted(lb.items(), key=lambda item: item[1]["vpg"], reverse=True))
html_content = update("vpg", html_content, lb)

lb = dict(sorted(lb.items(), key=lambda item: item[1]["lpg"], reverse=True))
html_content = update("lpg", html_content, lb)

lb = dict(sorted(lb.items(), key=lambda item: item[1]["worstBoss"], reverse=True))
html_content = update("worstBoss", html_content, lb)



html_content += """
<form onsubmit="event.preventDefault(); reorder();">
    <label for="order-by">Order By:</label>
    <select id="order-by" name="order-by">
        <option value="views">Views</option>
        <option value="likes">Likes</option>
        <option value="comments">Comments</option>
        <option value="length">Length</option>
        <option value="numBosses">Number of Bosses</option>
        <option value="vpg">Views Per Boss</option>
        <option value="lpg">Average Length</option>
        <option value="worstBoss">Worst Boss Views</option>
    </select>
    <button type="submit">Submit</button>
</form>
</body>
</html>
"""

# Write the HTML content to the file
with open(file_name, "w") as file:
    file.write(html_content)

JSONOBJ = json.dumps(JSONdict, indent=4)
with open("data.json", "w") as file:
    file.write(JSONOBJ)

def get_bossListYT_HTML(JSONdict):
    html = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Boss List</title>
            <link rel="stylesheet" href="style.css">
        </head>
        <body>
            <h1>Boss List</h1>
            <div class="app-container">
            <div id="bossLB" class="overview-container">
    """

    for game in JSONdict:
        print(game)
        print(JSONdict[game])

        vpg = JSONdict[game]['vpg']

        html += f"<div class='todo-item'><div class='left'>{game}</div><div class='right'>{round(vpg, 2)}</div></div>"
    
    html += """
            </div>
            </div>
        </body>
        </html>
    """

    return html

with open("bossListYT.html", "w") as file:
    content = get_bossListYT_HTML(JSONdict)
    file.write(content)
    