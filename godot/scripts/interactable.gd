extends StaticBody3D
class_name AirportInteractable

@export var interaction_title: String = "Airport information point"
@export_multiline var interaction_text: String = "This is a temporary interaction placeholder."

func interact(_player: Node) -> void:
    print("%s: %s" % [interaction_title, interaction_text])
