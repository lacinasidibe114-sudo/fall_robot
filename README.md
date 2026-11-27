<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=210&color=0:070A10,55:0B2A33,100:0FB5A0&text=Fall%20Robot&fontColor=E8F3F1&fontSize=46&fontAlignY=36&desc=Plateforme%20mobile%20d%27assistance%20%C2%B7%20ros2_control%20%C2%B7%20twist_mux&descAlignY=57&descSize=17&animation=fadeIn" alt="Fall Robot : Plateforme mobile d'assistance · ros2_control · twist_mux" width="100%" />

<p>
  <img src="https://img.shields.io/badge/ROS%202-Humble-22314E?style=flat-square&logo=ros&logoColor=white" alt="ROS 2 Humble" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Gazebo-Fortress-F58113?style=flat-square" alt="Gazebo Fortress" />
  <img src="https://img.shields.io/badge/ros2__control-hardware-0F766E?style=flat-square" alt="ros2_control hardware" />
</p>

<p><b><a href="https://lacinasidibe114-sudo.github.io/lacina-portfolio/">Portfolio</a> · <a href="https://github.com/lacinasidibe114-sudo">Tous mes projets</a></b></p>

</div>

## En bref

`fall_robot` est la **plateforme mobile** qui embarque la perception de [`Vision_ws`](https://github.com/lacinasidibe114-sudo/Vision_ws) : un robot à entraînement différentiel équipé d'un LiDAR 2D, capable de suivre une personne et de signaler une chute.

Le même modèle URDF sert en simulation et sur le robot réel. Un seul argument Xacro (`is_sim`) choisit le matériel utilisé par `ros2_control` :

| `is_sim` | Plugin matériel | Usage |
|---|---|---|
| `true` | `ign_ros2_control/IgnitionSystem` | Simulation Gazebo Fortress |
| `false` | `bumperbot_firmware/BumperbotInterface` | Robot réel (Arduino par port série, voir [`Diff_robot_real`](https://github.com/lacinasidibe114-sudo/Diff_robot_real)) |

## Points clés

- Description URDF/Xacro versionnée (`my_robot_v1`, `my_robot_v3`) avec LiDAR `gpu_lidar` et monde `small_house`.
- `diff_drive_controller` avec deux jeux de paramètres : simulation et robot réel.
- Contrôleur cinématique écrit à la main (`simple_controller.py`) : conversion `Twist` ↔ vitesses de roues par matrice inverse.
- Téléopération manette (`joy` + `joy_teleop`) et **multiplexage des commandes** avec `twist_mux`.
- Arrêt de sécurité prioritaire : le topic `safety_stop` verrouille toutes les autres sources.

## Priorités de commande (`twist_mux`)

```mermaid
flowchart LR
    J["joy_vel<br/>priorité 99"] --> MUX{{twist_mux}}
    K["key_vel<br/>priorité 90"] --> MUX
    N["cmd_vel (navigation / suivi)<br/>priorité 80"] --> MUX
    S["safety_stop<br/>verrou priorité 255"] -. bloque .-> MUX
    MUX --> R["twist_relay"] --> C["diff_drive_controller"]
    C --> HW["Gazebo ou Arduino"]
```

La manette garde toujours la main sur la navigation autonome, et un arrêt de sécurité l'emporte sur tout le reste.

## Structure

```text
fall_robot/src/
├── robot_description/
│   ├── urdf/        # my_robot*.urdf.xacro, bumperbot_gazebo.xacro, bumperbot_ros2_control.xacro
│   ├── launch/      # display.launch.py, gazebo_complet.launch.py
│   ├── rviz/        # display.rviz, gazebo.rviz
│   └── worlds/      # small_house.sdf
└── controller/
    ├── config/      # contrôleurs sim/réel, joy, twist_mux (topics + verrous)
    ├── launch/      # joystick_teleop.launch.py, real_robot.launch.py
    ├── simple_controller.py
    └── twist_relay.py
```

## Démarrage rapide

```bash
git clone https://github.com/lacinasidibe114-sudo/fall_robot.git ~/fall_robot
cd ~/fall_robot
rosdep install --from-paths src -y --ignore-src
colcon build && source install/setup.bash

# Visualisation du modèle
ros2 launch robot_description display.launch.py

# Simulation Gazebo (monde small_house + LiDAR)
ros2 launch robot_description gazebo_complet.launch.py

# Téléopération à la manette
ros2 launch controller joystick_teleop.launch.py

# Robot réel (nécessite bumperbot_firmware de Diff_robot_real)
ros2 launch controller real_robot.launch.py
```

## Projets liés

- [`Vision_ws`](https://github.com/lacinasidibe114-sudo/Vision_ws) : détection de chute et suivi de personne.
- [`Diff_robot_real`](https://github.com/lacinasidibe114-sudo/Diff_robot_real) : interface matérielle et firmware Arduino du robot réel.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&section=footer&height=110&color=0:0FB5A0,45:0B2A33,100:070A10" width="100%" alt="" />

<sub><b>Lacina Sidibé</b> · Élève-ingénieur Robotique &amp; IA · <a href="https://lacinasidibe114-sudo.github.io/lacina-portfolio/">Portfolio</a> · en recherche de PFE 2027</sub>

</div>
