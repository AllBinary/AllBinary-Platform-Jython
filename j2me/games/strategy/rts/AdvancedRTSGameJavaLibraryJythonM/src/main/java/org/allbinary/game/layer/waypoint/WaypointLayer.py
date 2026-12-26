# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot 
#   
# Generated Code Do Not Modify
# package org.allbinary.game.layer.waypoint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer


@java_inherited_overloads
class WaypointLayer(AdvancedRTSGameLayer):
    

    @java_hints(remoteInfo="RemoteInfo", parentLayer="PathFindingLayerInterface", groupInterface="list[Group]", rootName="str", name="str", animationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", proceduralAnimationInterfaceFactoryInterface="ProceduralAnimationInterfaceFactoryInterface", rectangle="Rectangle", x="int", y="int")
    def __init__(self, remoteInfo, parentLayer, groupInterface, rootName, name, animationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y):
        from ab.org.allbinary.game.layer.waypoint.CollidableWaypointBehavior import CollidableWaypointBehavior
        from ab.org.allbinary.game.layer.waypoint.Waypoint import Waypoint
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
        from ab.org.allbinary.game.layer.AdvancedRTSProperties import AdvancedRTSProperties
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.media.audio.AttackSound import AttackSound
        super(WaypointLayer, self).__init__(remoteInfo, parentLayer, AdvancedRTSProperties.createProperties(), groupInterface, rootName, name, Health(1000), NullRTSFormInputFactory.getInstance(), animationInterfaceFactoryInterface, animationInterfaceFactoryInterface, animationInterfaceFactoryInterface, animationInterfaceFactoryInterface, animationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y, TileLayerPositionIntoViewPosition())
        self.setCollidableInferface(CollidableWaypointBehavior(True))
        self.getWaypointBehavior().setWaypoint(Waypoint(self, AttackSound.getInstance()))
        self.setAnimationInterface(self.indexedButShouldBeRotationAnimationInterface)
    

    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface")
    def construct(self, rtsPlayerLayerInterface):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        self.percentCompleteP = 100
        self.initVisibility(rtsPlayerLayerInterface)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        if java_predicate(self, "isVisible"):
            java_super_call(super(WaypointLayer, self), "paint", graphics)
    

    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        try:
            self.indexedButShouldBeRotationAnimationInterface.nextFrame()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "processTick", e)
    

    @java_hints(damage="int", damageType="int")
    def damage(self, damage, damageType):
        pass
    

    # throws Exception
    @java_hints(damageType="int")
    def getDamage(self, damageType):
        return 0
    

    # throws Exception
    @java_hints(destroyed="bool")
    def setDestroyed(self, destroyed):
        from ab.org.allbinary.game.layer.waypoint.WaypointCellPositionHistory import WaypointCellPositionHistory
        java_super_call(super(WaypointLayer, self), "setDestroyed", destroyed)
        if java_predicate(self, "isDestroyed"):
            WaypointCellPositionHistory.getInstance().removeLayer(self)
    

    def getType(self):
        return WaypointLayer.getStaticType()
    

    @staticmethod
    def getStaticType():
        return 4
    

    def isSelfUpgradeable(self):
        return False
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
# from org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
# from org.allbinary.game.health.Health import Health
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
# from org.allbinary.game.layer.AdvancedRTSProperties import AdvancedRTSProperties
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.media.audio.AttackSound import AttackSound


