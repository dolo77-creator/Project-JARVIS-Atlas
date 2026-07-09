from atlas import Atlas

atlas = Atlas()

print("Atlas Version:", atlas.version())

project = atlas.projects.create(

    name="Project JARVIS",

    description="AI Operating Platform",

)

print()

print("Created Project:")

print(project.id)

print(project.name)

print()

print("Projects:")

for item in atlas.projects.list():

    print(item.id, item.name)