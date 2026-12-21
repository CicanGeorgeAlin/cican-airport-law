extends CharacterBody3D
class_name CicanPlayerController

@export var move_speed: float = 4.5
@export var acceleration: float = 14.0
@export var gravity: float = 18.0
@export var mouse_sensitivity: float = 0.0025
@export var camera_distance: float = 4.2
@export var camera_height: float = 1.65

@onready var camera_pivot: Node3D = $CameraPivot
@onready var camera: Camera3D = $CameraPivot/Camera3D
@onready var interaction_ray: RayCast3D = $CameraPivot/Camera3D/InteractionRay

var camera_yaw: float = 0.0
var camera_pitch: float = -0.12

func _ready() -> void:
    camera.position = Vector3(0.0, 0.0, camera_distance)
    camera_pivot.position.y = camera_height
    camera_pivot.rotation = Vector3(camera_pitch, camera_yaw, 0.0)
    interaction_ray.target_position = Vector3(0.0, 0.0, -3.0)
    interaction_ray.enabled = true

func _unhandled_input(event: InputEvent) -> void:
    if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_RIGHT:
        Input.mouse_mode = Input.MOUSE_MODE_CAPTURED if event.pressed else Input.MOUSE_MODE_VISIBLE
    elif event is InputEventMouseMotion and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
        camera_yaw -= event.relative.x * mouse_sensitivity
        camera_pitch = clampf(camera_pitch - event.relative.y * mouse_sensitivity, -0.75, 0.35)
        camera_pivot.rotation = Vector3(camera_pitch, camera_yaw, 0.0)
    elif event.is_action_pressed("interact"):
        _try_interact()

func _physics_process(delta: float) -> void:
    var input_2d := Input.get_vector("move_left", "move_right", "move_forward", "move_back")
    var direction := (global_transform.basis * Vector3(input_2d.x, 0.0, input_2d.y)).normalized()
    var target_velocity := direction * move_speed
    velocity.x = move_toward(velocity.x, target_velocity.x, acceleration * delta)
    velocity.z = move_toward(velocity.z, target_velocity.z, acceleration * delta)
    if not is_on_floor():
        velocity.y -= gravity * delta
    elif velocity.y < 0.0:
        velocity.y = 0.0
    move_and_slide()

func _try_interact() -> void:
    if not interaction_ray.is_colliding():
        return
    var target := interaction_ray.get_collider()
    if target != null and target.has_method("interact"):
        target.interact(self)
