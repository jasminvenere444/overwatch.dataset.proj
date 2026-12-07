import csv


def get_csv_data(filename):
  data_rows = []
  with open(filename, "r") as f:
    contents = csv.DictReader(f)
    for row in contents:
      data_rows.append(row)
  return data_rows


def get_heroes(data_rows):
  hero_list = []
  for row in data_rows:
    if row["Heroes"] and row["Heroes"] not in hero_list:
      hero_list.append(row["Heroes"])
  return hero_list


def hero_stats(data_rows, hero_name):
  damage_total = 0
  life_total = 0
  count = 0
  double_rows = 0
  seen_rows = []

  for row in data_rows:
    if row["Heroes"] == hero_name:
      if row in seen_rows:
        double_rows += 1
      else:
        seen_rows.append(row)
        try:
          damage_total += float(row["dmg per sec "])
          life_total += float(row["Life"])
          count += 1
        except:
          pass

  if count > 0:
    avg_damage_per_sec = round(damage_total / count, 1)
    avg_life = round(life_total / count, 1)
  else:
    avg_damage_per_sec = 0
    avg_life = 0

  return {
      "hero": hero_name,
      "avg_damage_per_sec": avg_damage_per_sec,
      "avg_life": avg_life,
      "double_rows": double_rows,
  }


def hero_overall(data_rows, hero_list):
  summaries = []
  for hero_name in hero_list:
    one_hero = hero_stats(data_rows, hero_name)
    summaries.append(one_hero)
  return summaries


def write_hero_results(filename, summaries):
  with open(filename, "w") as f:
    f.write("Overwatch Hero \n")
    f.write("============================\n\n")
    for item in summaries:
      f.write(
          f"Hero: {item['hero']} | "
          f"Average Damage Per Second: {item['avg_damage_per_sec']} | "
          f"Average Life: {item['avg_life']} | "
          f"Duplicate Rows: {item['double_rows']}\n\n"
      )


overwatch_data = get_csv_data("Overwatch_edopic.csv")
print("Total rows:", len(overwatch_data))
print("Sample row:", overwatch_data[0])

heroes = get_heroes(overwatch_data)
print("Total unique heroes:", len(heroes))

all_summaries = hero_overall(overwatch_data, heroes)
write_hero_results("results.txt", all_summaries)

with open("results.txt", "r") as f:
 print(f.read())
