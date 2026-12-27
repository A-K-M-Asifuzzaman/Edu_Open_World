"""Unreal Editor (Python): the test level of the visual upgrade, its game mode and the timed walk used for every measurement.
    ns = {'__name__': 'slice'}; exec(open(...).read(), ns); await ns['main'](call_tool)
L_EDU_Slice01 is a copy of L_EDU_Campus; the original level is never changed."""
import unreal

EAL = unreal.EditorAssetLibrary
BT, DSL = 'BlueprintToolsets.BlueprintToolset.', 'BlueprintToolsets.BlueprintDslToolset.'
ROOT, LEVEL, U = '/Game/EDU/Slice01/Blueprints/', '/Game/EDU/Maps/L_EDU_Slice01', 145.0
P = lambda n: ROOT + n + '.' + n
# (x north, y west, units of 1.45 m). Sprint: court, hall, field path, letters, garden, painted path, stone sign. Then a slow walk past the entrance.
SPRINT = [(-6, -11.2), (-4.6, -5.5), (-5.6, -1.2), (-5.6, 1.4), (-5.6, -1.2), (-4.6, -5.5), (-4, -11), (2.6, -13.0), (3.2, -14.6), (5.37, -19.2), (6.9, -23.6), (6.9, -24.7),
          (4.35, -31.9), (0, -22), (-8, -26), (-13.4, -21.5), (-5, -15), (-8, -11.5), (-13, -11.05), (-19.6, -11.05), (-13, -11.05)]
WALK_ON = [(-6, -11), (2.6, -11.5), (6.5, -10), (2.6, -13.0), (3.2, -14.6), (5.37, -19.2)]
CONTROLLER = '''(event `self.ReceiveBeginPlay`
  (`parent.ReceiveBeginPlay`)
  ; A packaged game reads the first mouse capture as one huge movement and looks at the floor: ignore the mouse for a second
  (`self.SetIgnoreLookInput` true)
  ; The very first picture takes up to a second while the graphics card gets its programs: stay black, then fade in
  (`PlayerCameraManager.SetManualCameraFade` :`self` (`self.PlayerCameraManager`) :`InFadeAmount` 1.0 :`bInFadeAudio` false)
  (`KismetSystemLibrary.Delay` 1.0)
  (`self.SetIgnoreLookInput` false)
  (`PlayerCameraManager.StartCameraFade` :`self` (`self.PlayerCameraManager`) :`FromAlpha` 1.0 :`ToAlpha` 0.0 :`Duration` 1.0))
'''
WALK = '''(event `self.ReceiveBeginPlay`
  ; Test tool. Does nothing unless the game is started with -EDUTimed
  (if (`KismetSystemLibrary.ParseParam` (`KismetSystemLibrary.GetCommandLine`) "EDUTimed")
    (`KismetSystemLibrary.ExecuteConsoleCommand` "r.VSync 0")
    (`KismetSystemLibrary.ExecuteConsoleCommand` "t.MaxFPS 0")
    (`KismetSystemLibrary.ExecuteConsoleCommand` "csvprofile start")
    (`KismetSystemLibrary.Delay` 6.0)
    (set `self.Walking` true)
    (`KismetSystemLibrary.Delay` 54.0)
    (`KismetSystemLibrary.ExecuteConsoleCommand` "csvprofile stop")
    (`KismetSystemLibrary.ExecuteConsoleCommand` "shot")
    (`KismetSystemLibrary.PrintString` (`KismetStringLibrary.Concat_StrStr` "EDUTimed finished, laps: " (`KismetStringLibrary.Conv_IntToString` (`self.Laps`))))
    (`KismetSystemLibrary.Delay` 4.0)
    (`KismetSystemLibrary.ExecuteConsoleCommand` "quit")))

(event `self.ReceiveTick`
  (if (`self.Walking`)
    (bind Me (`GameplayStatics.GetPlayerCharacter` 0))
    (bind Goal (`KismetArrayLibrary.Array_Get` (`self.Points`) (`self.Next`)))
    (bind Here (`Actor.K2_GetActorLocation` Me))
    (bind Way (`KismetMathLibrary.MakeVector` (- (.x Goal) (.x Here)) (- (.y Goal) (.y Here)) 0.0))
    (if (< (`KismetMathLibrary.VSize` Way) 45.0)
      (bind Following (mod (+ (`self.Next`) 1) (`KismetArrayLibrary.Array_Length` (`self.Points`))))
      (if (== Following 0)
        (set `self.Laps` (+ (`self.Laps`) 1)))
      (set `self.Next` Following)
     (else
      (bind Turn (`KismetMathLibrary.RInterpTo` (`Pawn.GetControlRotation` Me) (`KismetMathLibrary.MakeRotator` 0.0 -6.0 (.yaw (`KismetMathLibrary.Conv_VectorToRotator` Way))) (`GameplayStatics.GetWorldDeltaSeconds`) 5.0))
      (`Controller.SetControlRotation` :`self` (`Pawn.GetController` Me) :`NewRotation` Turn)
      (set `CharacterMovementComponent.MaxWalkSpeed` (`Character.CharacterMovement` Me) (.z Goal))
      (`Pawn.AddMovementInput` :`self` Me :`WorldDirection` (`KismetMathLibrary.Normal` Way) :`ScaleValue` 1.0)))))
'''


async def main(call_tool):
    out, act = {}, unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if world.get_outermost().get_name() != LEVEL:
        raise RuntimeError("Open %s first" % LEVEL)
    for n, t in (('BP_S01_TimedWalk', WALK), ('BP_S01_PlayerController', CONTROLLER)):
        r = await call_tool(DSL + 'Write', assetPath=P(n), dsl=t)
        out[n] = str(await call_tool(BT + 'CompileBlueprint', blueprint={'refPath': P(n)}))
    pts = [unreal.Vector(y * U, x * U, v) for v, r in ((700, SPRINT), (350, WALK_ON)) for x, y in r]
    cls, gm = (EAL.load_blueprint_class(ROOT + n) for n in ('BP_S01_TimedWalk', 'BP_S01_GameMode'))
    unreal.get_default_object(cls).set_editor_property('Points', pts)
    walk = [a for a in act.get_all_level_actors() if a.get_class() == cls] or [act.spawn_actor_from_class(cls, unreal.Vector(0, 0, 500))]
    walk[0].set_actor_label('S01_TimedWalk (test tool)'); walk[0].set_folder_path('Tools')
    unreal.get_default_object(gm).set_editor_property('player_controller_class', EAL.load_blueprint_class(ROOT + 'BP_S01_PlayerController'))
    world.get_world_settings().set_editor_property('default_game_mode', gm)
    out['compile gm'] = str(await call_tool(BT + 'CompileBlueprint', blueprint={'refPath': P('BP_S01_GameMode')}))
    d = unreal.get_default_object(EAL.load_blueprint_class(ROOT + 'BP_S01_GameMode'))
    out['classes'] = [str(d.get_editor_property(k).get_name()) for k in ('player_controller_class', 'default_pawn_class')]
    out['points'] = len(walk[0].get_editor_property('Points'))
    out['saved'] = EAL.save_directory('/Game/EDU/Slice01'), unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
    out['actors'] = len(act.get_all_level_actors())
    return out
