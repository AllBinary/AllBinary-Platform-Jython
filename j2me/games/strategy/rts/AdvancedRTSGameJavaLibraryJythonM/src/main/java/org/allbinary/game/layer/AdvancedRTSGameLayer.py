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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.combat.destroy.event.DestroyedEventListenerInterface import DestroyedEventListenerInterface
from ab.org.allbinary.game.layer.RTSLayer import RTSLayer


@java_inherited_overloads
class AdvancedRTSGameLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RTSLayer, DestroyedEventListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("shakeListener", None)
        vars(self).setdefault("vibration", None)
        vars(self).setdefault("duration", 0)
        vars(self).setdefault("parentLayer", None)
        vars(self).setdefault("waypointBehaviorBase", None)

    def _init_fields(self):
        from ab.org.allbinary.game.tick.NullTickable import NullTickable
        if "shakeListener" not in vars(self): self.shakeListener = None
        if "vibration" not in vars(self): self.vibration = None
        if "duration" not in vars(self): self.duration = 0
        self.parentLayer = NullPathFindingLayer.NULL_PATH_FINDING_LAYER
        self.waypointBehaviorBase = NullTickable.getInstance()
    

    # throws Exception
    @staticmethod
    def createSimulated():
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        from ab.org.allbinary.game.layer.AdvancedRTSProperties import AdvancedRTSProperties
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.identification.GroupFactory import GroupFactory
        from ab.org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        nullAnimationInterfaceFactoryInterface = NullAnimationFactory.getFactoryInstance()
        nullIndexedAnimationInterfaceFactoryInterface = NullIndexedAnimationFactory.getFactoryInstance()
        return AdvancedRTSGameLayer(RemoteInfo.REMOTE_INFO, NullPathFindingLayer.NULL_PATH_FINDING_LAYER, AdvancedRTSProperties.createPropertiesSimulated(), GroupFactory.getInstance().NULL_GROUP_ARRAY, StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING, Health.NULL_HEALTH, NullRTSFormInputFactory.getInstance(), nullAnimationInterfaceFactoryInterface, nullIndexedAnimationInterfaceFactoryInterface, nullAnimationInterfaceFactoryInterface, nullAnimationInterfaceFactoryInterface, nullIndexedAnimationInterfaceFactoryInterface, NullIndexedAnimationFactory.getFactoryInstance(), RectangleFactory.SINGLETON, 0, 0, TileLayerPositionIntoViewPosition())
    

    @java_hints(remoteInfo="RemoteInfo", parentLayer="PathFindingLayerInterface", advancedRTSProperties="AdvancedRTSProperties", groupInterface="list[Group]", rootName="str", name="str", healthInterface="Health", rtsFormInput="RTSFormInput", animationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", emptyAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", baseAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", buildAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", verticleBuildAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", proceduralAnimationInterfaceFactoryInterface="ProceduralAnimationInterfaceFactoryInterface", rectangle="Rectangle", x="int", y="int", viewPosition="ViewPositionBase")
    def __init__(self, remoteInfo, parentLayer, advancedRTSProperties, groupInterface, rootName, name, healthInterface, rtsFormInput, animationInterfaceFactoryInterface, emptyAnimationInterfaceFactoryInterface, baseAnimationInterfaceFactoryInterface, buildAnimationInterfaceFactoryInterface, verticleBuildAnimationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y, viewPosition):
        AdvancedRTSGameLayer._java_defaults(self)
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(AdvancedRTSGameLayer, self).__init__(remoteInfo, groupInterface, rootName, name, healthInterface, rtsFormInput, animationInterfaceFactoryInterface, emptyAnimationInterfaceFactoryInterface, baseAnimationInterfaceFactoryInterface, buildAnimationInterfaceFactoryInterface, verticleBuildAnimationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y, viewPosition)
        AdvancedRTSGameLayer._init_fields(self)
        self.setVisible(False)
        self.setWaypointBehavior(WaypointBehaviorBase())
        self.shakeListener = advancedRTSProperties.shakeListener
        self.vibration = advancedRTSProperties.vibration
        self.duration = advancedRTSProperties.duration
        self.setParentLayer(parentLayer)
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap")
    def updateWaypointBehavior(self, geographicMapInterface):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        java_super_call(super(AdvancedRTSGameLayer, self), "updateWaypointBehavior", geographicMapInterface)
        self.getWaypointBehavior().getWaypoint().setAllBinaryGameLayerManager(self.allBinaryGameLayerManagerP)
    

    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface")
    def initVisibility(self, rtsPlayerLayerInterface):
        from ab.org.allbinary.game.GameTypeFactory import GameTypeFactory
        advancedRTSPlayerLayerInterface = rtsPlayerLayerInterface
        if java_predicate(advancedRTSPlayerLayerInterface, "isLocalPlayer") or advancedRTSPlayerLayerInterface.getGameType() is GameTypeFactory.getInstance().BOT:
            self.setVisible(True)
        else:
            self.setVisible(False)
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface")
    def construct(self, rtsPlayerLayerInterface):
        from ab.org.allbinary.game.layer.building.event.BuildingEventHandler import BuildingEventHandler
        java_super_call(super(AdvancedRTSGameLayer, self), "construct", rtsPlayerLayerInterface)
        self.initVisibility(rtsPlayerLayerInterface)
        BuildingEventHandler.getInstance().addListenerInterface(self.getWaypointBehavior().getWaypoint())
    

    # throws Exception
    @java_hints(destroyed="bool")
    def setDestroyed(self, destroyed):
        from ab.org.allbinary.game.layer.RTSLayerUtil import RTSLayerUtil
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
        from ab.org.allbinary.game.layer.building.event.BuildingEventHandler import BuildingEventHandler
        java_super_call(super(AdvancedRTSGameLayer, self), "setDestroyed", destroyed)
        if java_predicate(self, "isDestroyed"):
            BuildingEventHandler.getInstance().removeListener(self.getWaypointBehavior().getWaypoint())
            BuildingEventHandler.getInstance().removeListener(self)
            DestroyedEventHandler.getInstance().addListener(self)
            RTSLayerUtil.getInstance().destroyAndClear(self.getWaypointBehavior().getOwnedWaypointList())
    

    def getParentLayer(self):
        return self.parentLayer
    

    @java_hints(parentLayer="PathFindingLayerInterface")
    def setParentLayer(self, parentLayer):
        self.parentLayer = parentLayer
    

    def getWaypointBehavior(self):
        return self.waypointBehaviorBase
    

    @java_hints(unitWaypointHelper="WaypointBehaviorBase")
    def setWaypointBehavior(self, unitWaypointHelper):
        self.waypointBehaviorBase = unitWaypointHelper
    

    def getWaypointLogHelper(self):
        from ab.org.allbinary.game.layer.waypoint.WaypointLogHelper import WaypointLogHelper
        return self.waypointLogHelperP
    

    def getWaypoint2LogHelper(self):
        from ab.org.allbinary.game.layer.waypoint.Waypoint2LogHelper import Waypoint2LogHelper
        return self.waypoint2LogHelperP
    

    def getWaypointRunnableLogHelper(self):
        from ab.org.allbinary.game.layer.waypoint.WaypointRunnableLogHelper import WaypointRunnableLogHelper
        return self.waypointRunnableLogHelperP
    

    def shouldAddWaypointFromBuilding(self):
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        if self.parentLayer is not NullPathFindingLayer.NULL_PATH_FINDING_LAYER:
            parentAdvancedRTSGameLayer = self.parentLayer
            if parentAdvancedRTSGameLayer.getType() != 1:
                return True
        return False
    

    def isWaypointListEmptyOrOnlyTargets(self):
        if self.getType() != 1:
            return True
        return False
    

    # throws Exception
    @java_hints(allbinaryLayer="AllBinaryLayer", cellPosition="GeographicMapCellPosition")
    def buildingChase(self, allbinaryLayer, cellPosition):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.math.FrameUtil import FrameUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapDirectionUtil import GeographicMapDirectionUtil
        geographicMapCellPosition = self.getCurrentGeographicMapCellPosition()
        buildingDirection = GeographicMapDirectionUtil.getInstance().getDirectionFromCellPositionToAdjacentCellPosition(geographicMapCellPosition, cellPosition)
        angleInfo = self.getRotationAnimationInterface().getAngleInfoP()
        angle = FrameUtil.getInstance().adjustAngleToFrameAngle(angleInfo.getAngle() + 90)
        gameKeyEventFactory = GameKeyEventFactory.getInstance()
        if buildingDirection is DirectionFactory.getInstance().UP:
            self.rtsLayer2LogHelper.buildingAbove(self)
            if angle > 180 and angle < 360:
                self.rtsLayer2LogHelper.buildingChaseLeft(self, angle)
                self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.LEFT))
                if angle <= 190:
                    return True
            else:
                self.rtsLayer2LogHelper.buildingChaseRight(self, angle)
                self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.RIGHT))
                if angle >= 170:
                    return True
        elif buildingDirection is DirectionFactory.getInstance().DOWN:
            self.rtsLayer2LogHelper.buildingDown(self)
            if angle > 180 and angle < 360:
                self.rtsLayer2LogHelper.buildingChaseLeft(self, angle)
                self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.RIGHT))
                if angle > 315:
                    return True
            else:
                self.rtsLayer2LogHelper.buildingChaseRight(self, angle)
                self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.LEFT))
                if angle < 45:
                    return True
        elif buildingDirection is DirectionFactory.getInstance().LEFT:
            self.rtsLayer2LogHelper.buildingLeft()
            if angle > 90 and angle < 270:
                self.rtsLayer2LogHelper.buildingChaseDown(self, angle)
                self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.LEFT))
                if angle < 135:
                    return True
            else:
                self.rtsLayer2LogHelper.buildingChaseUp(self, angle)
                self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.RIGHT))
                if angle > 45:
                    return True
        elif buildingDirection is DirectionFactory.getInstance().RIGHT:
            self.rtsLayer2LogHelper.buildingRight()
            if angle > 90 and angle < 270:
                self.rtsLayer2LogHelper.buildingChaseDown(self, angle)
                self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.RIGHT))
                if angle > 225:
                    return True
            else:
                self.rtsLayer2LogHelper.buildingChaseUp(self, angle)
                self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.LEFT))
                if angle < 315 and angle > 180:
                    return True
        else:
            return True
        return False
    

    # throws Exception
    def getSurroundingGeographicMapCellPositionList(self):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        geographicMapCompositeInterface = self.allBinaryGameLayerManagerP
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        self.geographicMapCellPositionAreaBase.update(geographicMapInterface)
        return self.geographicMapCellPositionAreaBase.getSurroundingGeographicMapCellPositionList()
    

    @java_hints(selected="bool")
    def setSelected(self, selected):
        from ab.org.allbinary.game.layer.waypoint.Waypoint2LogHelper import Waypoint2LogHelper
        from ab.org.allbinary.game.layer.waypoint.Waypoint2SelectedLogHelper import Waypoint2SelectedLogHelper
        from ab.org.allbinary.game.layer.waypoint.WaypointLogHelper import WaypointLogHelper
        from ab.org.allbinary.game.layer.waypoint.WaypointRunnableLogHelper import WaypointRunnableLogHelper
        from ab.org.allbinary.game.layer.waypoint.WaypointRunnableSelectedLogHelper import WaypointRunnableSelectedLogHelper
        from ab.org.allbinary.game.layer.waypoint.WaypointSelectedLogHelper import WaypointSelectedLogHelper
        java_super_call(super(AdvancedRTSGameLayer, self), "setSelected", selected)
        if self.debug:
            if selected:
                self.waypointLogHelperP = WaypointSelectedLogHelper.getInstance()
                self.waypoint2LogHelperP = Waypoint2SelectedLogHelper.getInstance()
                self.waypointRunnableLogHelperP = WaypointRunnableSelectedLogHelper.getInstance()
            else:
                self.waypointLogHelperP = WaypointLogHelper.getInstance()
                self.waypoint2LogHelperP = Waypoint2LogHelper.getInstance()
                self.waypointRunnableLogHelperP = WaypointRunnableLogHelper.getInstance()
    

    @java_hints(destroyedEvent="DestroyedEvent")
    def onDestroyed(self, destroyedEvent):
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
        from ab.org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        try:
            layerInterface = destroyedEvent.getLayerInterface()
            if layerInterface is self:
                DestroyedEventHandler.getInstance().removeListener(self)
                waypoint = self.getWaypointBehavior().getWaypoint()
                waypoint.reset()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onDestroyed", e)
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
# from org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
# from org.allbinary.animation.transition.shake.ShakeAnimationListener import ShakeAnimationListener
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.game.GameTypeFactory import GameTypeFactory
# from org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
# from org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
# from org.allbinary.game.health.Health import Health
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.identification.GroupFactory import GroupFactory
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
# from org.allbinary.game.input.form.RTSFormInput import RTSFormInput
# from org.allbinary.game.layer.building.event.BuildingEventHandler import BuildingEventHandler
# from org.allbinary.game.layer.waypoint.Waypoint2LogHelper import Waypoint2LogHelper
# from org.allbinary.game.layer.waypoint.Waypoint2SelectedLogHelper import Waypoint2SelectedLogHelper
# from org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
# from org.allbinary.game.layer.waypoint.WaypointLogHelper import WaypointLogHelper
# from org.allbinary.game.layer.waypoint.WaypointRunnableLogHelper import WaypointRunnableLogHelper
# from org.allbinary.game.layer.waypoint.WaypointRunnableSelectedLogHelper import WaypointRunnableSelectedLogHelper
# from org.allbinary.game.layer.waypoint.WaypointSelectedLogHelper import WaypointSelectedLogHelper
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.game.tick.NullTickable import NullTickable
# from org.allbinary.game.tick.TickableInterface import TickableInterface
# from org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.math.FrameUtil import FrameUtil
# from org.allbinary.media.AllBinaryVibrationME import AllBinaryVibrationME
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.media.graphics.geography.map.GeographicMapDirectionUtil import GeographicMapDirectionUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.view.ViewPositionBase import ViewPositionBase
from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer


