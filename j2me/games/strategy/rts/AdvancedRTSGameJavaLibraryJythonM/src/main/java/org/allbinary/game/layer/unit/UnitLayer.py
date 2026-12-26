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
# package org.allbinary.game.layer.unit

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import math
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
from ab.org.allbinary.game.layer.building.event.BuildingEventListenerInterface import BuildingEventListenerInterface
from ab.org.allbinary.game.tracking.TrackingEventListenerInterface import TrackingEventListenerInterface


@java_inherited_overloads
class UnitLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AdvancedRTSGameLayer, BuildingEventListenerInterface, TrackingEventListenerInterface))
    partialPositionList = None
    SENSOR_RANGE_MULTIPLIER = 6
    MOVE = "Moving"
    def _java_defaults(self):
        vars(self).setdefault("basicColorFactory", None)
        vars(self).setdefault("groupCommonFactory", None)
        vars(self).setdefault("layerPartialCellPositionsUtil", None)
        vars(self).setdefault("layerDistanceUtil", None)
        vars(self).setdefault("angleFactory", None)
        vars(self).setdefault("cellPositionFactory", None)
        vars(self).setdefault("maxResourceLoad", 0)
        vars(self).setdefault("vehicleProperties", None)
        vars(self).setdefault("accelerationBasicDecimal", None)
        vars(self).setdefault("decelerationBasicDecimal", None)
        vars(self).setdefault("trackingEvent", None)
        vars(self).setdefault("damageFloaters", None)
        vars(self).setdefault("damageFloatersPaintableInterface", None)
        vars(self).setdefault("healthBar", None)
        vars(self).setdefault("moveSoundInterface", None)
        vars(self).setdefault("initResourceAnimation", None)
        vars(self).setdefault("resourceAnimation", None)
        vars(self).setdefault("initPathAnimation", None)
        vars(self).setdefault("pathAnimation", None)
        vars(self).setdefault("captionAnimationHelper", None)
        vars(self).setdefault("decalAnimation", None)
        vars(self).setdefault("waypointLayerInterfaceFactoryInterface", None)
        vars(self).setdefault("resourceLoad", 0)
        vars(self).setdefault("weaponRange", 0)
        vars(self).setdefault("rtsLogHelper", None)
        vars(self).setdefault("rotationAnimationInterfaceP", None)
        vars(self).setdefault("movementAngle", None)
        vars(self).setdefault("steeringInsideGeographicMapCellPosition", None)
        vars(self).setdefault("sensorGeographicMapCellPositionList", None)
        vars(self).setdefault("CAPITAL_EVENT", None)

    def _init_fields(self):
        from ab.org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
        from ab.org.allbinary.animation.caption.CaptionAnimationHelper import CaptionAnimationHelper
        from ab.org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
        from ab.org.allbinary.game.layer.LayerCaptionResources import LayerCaptionResources
        from ab.org.allbinary.game.layer.RTSLayerLogHelper import RTSLayerLogHelper
        from ab.org.allbinary.game.layer.capital.event.CapitalEvent import CapitalEvent
        from ab.org.allbinary.game.layer.geographic.map.LayerPartialCellPositionsUtil import LayerPartialCellPositionsUtil
        from ab.org.allbinary.graphics.CellPositionFactory import CellPositionFactory
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.LayerDistanceUtil import LayerDistanceUtil
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.basicColorFactory = BasicColorFactory.getInstance()
        self.groupCommonFactory = GroupCommonFactory.getInstance()
        self.layerPartialCellPositionsUtil = LayerPartialCellPositionsUtil.getInstance()
        self.layerDistanceUtil = LayerDistanceUtil.getInstance()
        self.angleFactory = AngleFactory.getInstance()
        self.cellPositionFactory = CellPositionFactory.getInstance()
        if "maxResourceLoad" not in vars(self): self.maxResourceLoad = 0
        if "vehicleProperties" not in vars(self): self.vehicleProperties = None
        self.accelerationBasicDecimal = BasicDecimal(1600)
        self.decelerationBasicDecimal = BasicDecimal(-1000)
        if "trackingEvent" not in vars(self): self.trackingEvent = None
        if "damageFloaters" not in vars(self): self.damageFloaters = None
        if "damageFloatersPaintableInterface" not in vars(self): self.damageFloatersPaintableInterface = None
        if "healthBar" not in vars(self): self.healthBar = None
        if "moveSoundInterface" not in vars(self): self.moveSoundInterface = None
        if "initResourceAnimation" not in vars(self): self.initResourceAnimation = None
        self.resourceAnimation = NullIndexedAnimationFactory.getFactoryInstance().getInstance(0)
        if "initPathAnimation" not in vars(self): self.initPathAnimation = None
        self.pathAnimation = NullAnimationFactory.getFactoryInstance().getInstance(0)
        self.captionAnimationHelper = CaptionAnimationHelper(FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance().get(LayerCaptionResources.getInstance().RESOURCE).getInstance(0), -23, -25, 6, 0)
        if "decalAnimation" not in vars(self): self.decalAnimation = None
        if "waypointLayerInterfaceFactoryInterface" not in vars(self): self.waypointLayerInterfaceFactoryInterface = None
        self.resourceLoad = 0
        if "weaponRange" not in vars(self): self.weaponRange = 0
        self.rtsLogHelper = RTSLayerLogHelper.getInstance()
        if "rotationAnimationInterfaceP" not in vars(self): self.rotationAnimationInterfaceP = None
        self.movementAngle = self.angleFactory.NOT_ANGLE
        self.steeringInsideGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.sensorGeographicMapCellPositionList = BasicArrayListD()
        self.CAPITAL_EVENT = CapitalEvent(self)
    

    @java_hints(remoteInfo="RemoteInfo", parentLayer="PathFindingLayerInterface", advancedRTSProperties="AdvancedRTSProperties", groupInterface="list[Group]", rootName="str", name="str", vehicleProperties="VehicleProperties", healthInterface="Health", maxResourceLoad="int", moveSoundInterface="Sound", waypointLayerInterfaceFactoryInterface="LayerInterfaceFactoryInterface", animationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", emptyAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", baseAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", buildAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", verticleBuildAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", decalAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", resourceAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", proceduralAnimationInterfaceFactoryInterface="ProceduralAnimationInterfaceFactoryInterface", rectangle="Rectangle", direction="Direction", x="int", y="int", z="int", viewPosition="ViewPositionBase")
    def __init__(self, remoteInfo, parentLayer, advancedRTSProperties, groupInterface, rootName, name, vehicleProperties, healthInterface, maxResourceLoad, moveSoundInterface, waypointLayerInterfaceFactoryInterface, animationInterfaceFactoryInterface, emptyAnimationInterfaceFactoryInterface, baseAnimationInterfaceFactoryInterface, buildAnimationInterfaceFactoryInterface, verticleBuildAnimationInterfaceFactoryInterface, decalAnimationInterfaceFactoryInterface, resourceAnimationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, direction, x, y, z, viewPosition):
        UnitLayer._java_defaults(self)
        from ab.org.allbinary.game.layer.unit.CollidableUnitBehavior import CollidableUnitBehavior
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.game.combat.damage.DamageFloaters import DamageFloaters
        from ab.org.allbinary.game.combat.damage.PtsDamageFloaters import PtsDamageFloaters
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.health.HealthBar import HealthBar
        from ab.org.allbinary.game.health.HealthBarTwodAnimation import HealthBarTwodAnimation
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.input.form.WaypointRTSFormInput import WaypointRTSFormInput
        from ab.org.allbinary.game.layer.AdvancedRTSProperties import AdvancedRTSProperties
        from ab.org.allbinary.game.layer.LinePathRelativeAnimation import LinePathRelativeAnimation
        from ab.org.allbinary.game.layer.PathAnimation import PathAnimation
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.VehicleProperties import VehicleProperties
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
        from ab.org.allbinary.media.audio.Sound import Sound
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(UnitLayer, self).__init__(remoteInfo, parentLayer, advancedRTSProperties, groupInterface, rootName, name, healthInterface, WaypointRTSFormInput(groupInterface, True), animationInterfaceFactoryInterface, emptyAnimationInterfaceFactoryInterface, baseAnimationInterfaceFactoryInterface, buildAnimationInterfaceFactoryInterface, verticleBuildAnimationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y, viewPosition)
        UnitLayer._init_fields(self)
        self.setCollidableInferface(CollidableUnitBehavior(True))
        self.waypointLayerInterfaceFactoryInterface = waypointLayerInterfaceFactoryInterface
        self.maxResourceLoad = int(maxResourceLoad)
        self.moveSoundInterface = moveSoundInterface
        if Features.getInstance().isFeature(GameFeatureFactory.getInstance().DAMAGE_FLOATERS):
            self.damageFloaters = PtsDamageFloaters(self)
            self.damageFloatersPaintableInterface = self.damageFloaters
        else:
            self.damageFloatersPaintableInterface = NullPaintable.getInstance()
            self.damageFloaters = DamageFloaters()
        if Features.getInstance().isFeature(GameFeatureFactory.getInstance().HEALTH_BARS):
            self.healthBar = HealthBar(self, self.getHealthInterface(), HealthBarTwodAnimation(self, BasicHudFactory.getInstance().BOTTOMLEFT), -1)
        else:
            self.healthBar = NullPaintable.getInstance()
        self.decalAnimation = decalAnimationInterfaceFactoryInterface.getInstance(0)
        self.initResourceAnimation = resourceAnimationInterfaceFactoryInterface.getInstance(0)
        self.initResourceAnimation.setFrameByDirection(direction)
        self.decalAnimation.setFrameByDirection(direction)
        self.rotationAnimationInterfaceP = self.indexedButShouldBeRotationAnimationInterface
        self.rotationAnimationInterfaceP.setFrameByDirection(direction)
        self.setMaxLevel(12)
        self.vehicleProperties = vehicleProperties
        self.trackingEvent = TrackingEvent(self)
        self.initPathAnimation = PathAnimation(self, LinePathRelativeAnimation.getInstance())
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        java_super_call(super(UnitLayer, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
        self.initPathAnimation.setAllBinaryGameLayerManager(allBinaryGameLayerManager)
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap")
    def updateWaypointBehavior(self, geographicMapInterface):
        from ab.org.allbinary.game.layer.unit.UnitWaypointBehavior2 import UnitWaypointBehavior2
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.layer.waypoint.MultipassNoCacheWaypoint import MultipassNoCacheWaypoint
        from ab.org.allbinary.game.layer.waypoint.NoCacheWaypoint import NoCacheWaypoint
        from ab.org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
        from ab.org.allbinary.layer.Layer import Layer
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.media.audio.AttackSound import AttackSound
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = StdUtil.getInstance().createHashtable()
        hashtable.put(self.groupCommonFactory.ID, self.getGroupInterface())
        hashtable.put(Layer.ID, self)
        hashtable.put(AllBinaryGameLayerManager.ID, self.allBinaryGameLayerManagerP)
        self.setWaypointBehavior(UnitWaypointBehavior2(self, self.waypointLayerInterfaceFactoryInterface.getNextInstance(hashtable, self.x, self.y, self.z)))
        features = Features.getInstance()
        waypoint = (MultipassNoCacheWaypoint(self, AttackSound.getInstance()) if java_predicate(J2MEUtil, "isHTML") else NoCacheWaypoint(self, AttackSound.getInstance()))
        self.getWaypointBehavior().setWaypoint(waypoint)
        java_super_call(super(UnitLayer, self), "updateWaypointBehavior", geographicMapInterface)
        self.initRangeHack()
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface")
    def construct(self, rtsPlayerLayerInterface):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.building.event.BuildingEventHandler import BuildingEventHandler
        from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandlerFactory import WaypointEventHandlerFactory
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        java_super_call(super(UnitLayer, self), "construct", rtsPlayerLayerInterface)
        TrackingEventHandler.getInstance().addListenerInterface(self)
        WaypointEventHandlerFactory.getInstance(self.getGroupInterface()[0]).addListenerInterface(self.getUnitWaypointBehavior())
        BuildingEventHandler.getInstance().addListenerInterface(self)
        self.getUnitWaypointBehavior().setCurrentPathGeographicMapCellPosition(self.getCurrentGeographicMapCellPosition())
        self.updateSensorGeographicMapCellPositionList()
        self.getUnitWaypointBehavior().setLastPathGeographicMapCellPosition(self.getUnitWaypointBehavior().getCurrentPathGeographicMapCellPosition())
    

    # throws Exception
    def updateSensorGeographicMapCellPositionList(self):
        from ab.org.allbinary.game.input.form.VisibleCellPositionsSingleton import VisibleCellPositionsSingleton
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        if VisibleCellPositionsSingleton.getInstance().shouldProcess():
            currentGeographicMapCellPosition = self.getCurrentGeographicMapCellPosition()
            self.sensorGeographicMapCellPositionList.clear()
            self.sensorGeographicMapCellPositionList.add(currentGeographicMapCellPosition)
            sensorRange = (_jw if [_jw for _jw in (self.weaponRange * UnitLayer.SENSOR_RANGE_MULTIPLIER,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            geographicMapCompositeInterface = self.allBinaryGameLayerManagerP
            geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
            tiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
            totalCells = java_divide((java_divide(sensorRange, tiledLayer.getCellHeight())), 2)
            geographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
            column = currentGeographicMapCellPosition.getColumn()
            row = currentGeographicMapCellPosition.getRow()
            lastColumn = (_jw if [_jw for _jw in (column + totalCells,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            lastRow = (_jw if [_jw for _jw in (row + totalCells,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if lastColumn > tiledLayer.getColumns():
                lastColumn = tiledLayer.getColumns()
            if lastRow > tiledLayer.getRows():
                lastRow = tiledLayer.getRows()
            firstColumn = (_jw if [_jw for _jw in (column - totalCells,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            firstRow = (_jw if [_jw for _jw in (row - totalCells,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if firstColumn < 0:
                firstColumn = 0
            if firstRow < 0:
                firstRow = 0
            for index in range((_jw if [_jw for _jw in (lastColumn - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), firstColumn - 1, -1):
                for index2 in range((_jw if [_jw for _jw in (lastRow - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), firstRow - 1, -1):
                    geographicMapCellPosition = geographicMapCellPositionFactory.getAt(index, index2)
                    if not (self.sensorGeographicMapCellPositionList.contains(geographicMapCellPosition)):
                        self.sensorGeographicMapCellPositionList.add(geographicMapCellPosition)
    

    def getSensorGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.sensorGeographicMapCellPositionList
    

    def select(self):
        self.pathAnimation = self.initPathAnimation
        java_super_call(super(UnitLayer, self), "select")
    

    def deselect(self):
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        self.pathAnimation = NullAnimationFactory.getFactoryInstance().getInstance(0)
        java_super_call(super(UnitLayer, self), "deselect")
    

    @java_hints(selected="bool")
    def setSelected(self, selected):
        from ab.org.allbinary.game.layer.RTSLayer2LogHelper import RTSLayer2LogHelper
        from ab.org.allbinary.game.layer.RTSLayer2SelectedLogHelper import RTSLayer2SelectedLogHelper
        from ab.org.allbinary.game.layer.RTSLayerLogHelper import RTSLayerLogHelper
        from ab.org.allbinary.game.layer.RTSLayerSelectedLogHelper import RTSLayerSelectedLogHelper
        java_super_call(super(UnitLayer, self), "setSelected", selected)
        if selected:
            if self.debug:
                self.rtsLogHelper = RTSLayerSelectedLogHelper.getInstance()
            self.rtsLayer2LogHelper = RTSLayer2SelectedLogHelper.getInstance()
        else:
            if self.debug:
                self.rtsLogHelper = RTSLayerLogHelper.getInstance()
            self.rtsLayer2LogHelper = RTSLayer2LogHelper.getInstance()
    

    # throws Exception
    @java_hints(pathsList="BasicArrayList")
    def setClosestGeographicMapCellHistory(self, pathsList):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.rtsLogHelper.setClosestGeographicMapCellHistory(self, pathsList)
        closestIndex = -1
        shortestDistance = 2147483647
        currentDistance = 2147483647
        for index in range((_jw if [_jw for _jw in (pathsList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            geographicMapCellPositionBasicArrayList = pathsList.get(index)
            geographicMapCellPosition = geographicMapCellPositionBasicArrayList.get((_jw if [_jw for _jw in (geographicMapCellPositionBasicArrayList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            currentDistance = self.layerDistanceUtil.getDistanceAt(self, geographicMapCellPosition.getMidPoint())
            if currentDistance < shortestDistance:
                shortestDistance = currentDistance
                closestIndex = index
        if closestIndex >= 0:
            geographicMapCellPositionBasicArrayList = pathsList.get(closestIndex)
            geographicMapCellPosition = geographicMapCellPositionBasicArrayList.get(0)
            self.teleportTo(geographicMapCellPosition)
    

    # throws Exception
    @java_hints(geographicMapCellHistory="GeographicMapCellHistory", geographicMapCellPositionBasicArrayList="BasicArrayList")
    def init(self, geographicMapCellHistory, geographicMapCellPositionBasicArrayList):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        geographicMapCellHistory.trackAll(geographicMapCellPositionBasicArrayList)
    

    @java_hints(trackingEvent="TrackingEvent")
    def onMovement(self, trackingEvent):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        try:
            layerInterface = trackingEvent.getLayerInterface()
            if layerInterface.getGroupInterface()[0] != self.getGroupInterface()[0]:
                self.getUnitWaypointBehavior().getPossibleTargetList().add(layerInterface)
                layerInterface.onMovementFound(self.getTrackingEvent())
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onMovement", e)
    

    # throws Exception
    @java_hints(trackingEvent="TrackingEvent")
    def onMovementFound(self, trackingEvent):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        layerInterface = trackingEvent.getLayerInterface()
        if layerInterface.getGroupInterface()[0] != self.getGroupInterface()[0]:
            self.getUnitWaypointBehavior().getPossibleTargetList().add(layerInterface)
    

    def initRangeHack(self):
        from ab.org.allbinary.animation.vector.AdjustedCircleAnimation import AdjustedCircleAnimation
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        basicWeaponPart = self.getPartInterfaceArray()[0]
        weaponProperties = basicWeaponPart.getWeaponProperties()
        self.weaponRange = weaponProperties.getRange()
        self.initRangeAnimation = AdjustedCircleAnimation.createW(self.weaponRange, self.weaponRange, self.getWidth(), self.basicColorFactory.GREEN)
        sensorRange = (_jw if [_jw for _jw in (self.weaponRange * UnitLayer.SENSOR_RANGE_MULTIPLIER,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.initSensorRangeAnimation = AdjustedCircleAnimation.createW(sensorRange, sensorRange, self.getWidth(), self.basicColorFactory.RED)
        self.getUnitWaypointBehavior().initRange(self.weaponRange)
        setattr(self.fireTimeHelper, "delay", (int(weaponProperties.getReloadTime())))
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processBuiltTick(self, allBinaryLayerManager):
        from ab.org.allbinary.ag.weapon.media.audio.ExplosionBasicSound import ExplosionBasicSound
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        if not (java_predicate(self.getHealthInterface(), "isAlive")):
            if java_predicate(self, "isReadyForExplosion"):
                currentFrame = self.destroyAnimationInterface.getFrame()
                size = self.destroyAnimationInterface.getSize() - 1
                if currentFrame == size:
                    if not (java_predicate(self.getHealthInterface(), "isAlive")):
                        self.setDestroyed(True)
                else:
                    self.destroyAnimationInterface.nextFrame()
            else:
                self.setAnimationInterface(self.destroyAnimationInterface)
                SecondaryPlayerQueueFactory.getInstance().add(ExplosionBasicSound.getInstance())
                self.shakeListener.onSmallShakeEvent()
                self.vibration.vibrate(self.duration, 0, 0)
                self.setReadyForExplosion(True)
        else:
            java_super_call(super(UnitLayer, self), "processBuiltTick", allBinaryLayerManager)
        self.captionAnimationHelper.tick()
        self.getUnitWaypointBehavior().processTick(allBinaryLayerManager)
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def teleportTo(self, geographicMapCellPosition):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        point = geographicMapCellPosition.getMidPoint()
        self.setPosition(point.getX() - self.getHalfWidth(), point.getY() - self.getHalfHeight(), self.z)
    

    # throws Exception
    def getCurrentGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
        geographicMapCompositeInterface = self.allBinaryGameLayerManagerP
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        geographicMapCellPosition = geographicMapInterface.getCellPositionAtXY(self.x + self.getHalfWidth(), self.y + self.getHalfHeight())
        raceTrackGeographicMap = geographicMapInterface
        if not (raceTrackGeographicMap.isValid(geographicMapCellPosition)):
            raise Exception("Position is not really on the map: " + java_str(geographicMapCellPosition))
        return geographicMapCellPosition
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def fire(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if java_predicate(self.fireTimeHelper, "isTimeTNT"):
            self.fireAll(layerManager)
        else:
            self.reload()
    

    # throws Exception
    def left(self):
        self.initResourceAnimation.previousRotation()
        self.decalAnimation.previousRotation()
        self.rotationAnimationInterfaceP.previousRotation()
    

    # throws Exception
    def right(self):
        self.initResourceAnimation.nextRotation()
        self.decalAnimation.nextRotation()
        self.rotationAnimationInterfaceP.nextRotation()
    

    def down(self):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        velocityProperties = self.getVehicleProperties().getVelocityProperties()
        if not (java_predicate(velocityProperties, "isOverXYMaxForwardVelocity")):
            self.accelerate(self.decelerationBasicDecimal)
    

    def up(self):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        velocityProperties = self.getVehicleProperties().getVelocityProperties()
        if not (java_predicate(velocityProperties, "isOverXYMaxForwardVelocity")):
            self.accelerate(self.accelerationBasicDecimal)
    

    def initInputProcessors(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.layer.special.SpecialDownGameInputProcessor import SpecialDownGameInputProcessor
        from ab.org.allbinary.game.layer.special.SpecialFireGameInputProcessor import SpecialFireGameInputProcessor
        from ab.org.allbinary.game.layer.special.SpecialLeftGameInputProcessor import SpecialLeftGameInputProcessor
        from ab.org.allbinary.game.layer.special.SpecialRightGameInputProcessor import SpecialRightGameInputProcessor
        from ab.org.allbinary.game.layer.special.SpecialUpGameInputProcessor import SpecialUpGameInputProcessor
        self.inputProcessorArray.__setitem__(Canvas.RIGHT, SpecialRightGameInputProcessor(self))
        self.inputProcessorArray.__setitem__(Canvas.LEFT, SpecialLeftGameInputProcessor(self))
        self.inputProcessorArray.__setitem__(Canvas.KEY_NUM0, SpecialFireGameInputProcessor(self))
        self.inputProcessorArray[Canvas.KEY_POUND] = self.inputProcessorArray[Canvas.KEY_NUM0]
        self.inputProcessorArray.__setitem__(Canvas.DOWN, SpecialDownGameInputProcessor(self))
        self.inputProcessorArray.__setitem__(Canvas.UP, SpecialUpGameInputProcessor(self))
        java_super_call(super(UnitLayer, self), "initInputProcessors")
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def processInput(self, layerManager):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.game.input.event.GameKeyEventUtil import GameKeyEventUtil
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.getGameKeyEventList()
        size = list_.size()
        for index in range(0, size):
            anyType = list_.get(index)
            key = GameKeyEventUtil.getKey(anyType)
            self.inputProcessorArray[key].processEvent(layerManager, GameKeyEvent.NONE)
        list_.clear()
        self.groundFriction()
        self.move()
    

    @java_hints(accelerate="BasicDecimal")
    def accelerate(self, accelerate):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        self.getVehicleProperties().getVelocityProperties().addVelocityi(accelerate.getUnscaled(), int(self.rotationAnimationInterfaceP.getAngleInfoP().getAngle()), 90)
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def fireAll(self, layerManager):
        from ab.org.allbinary.game.part.weapon.SalvoInterface import SalvoInterface
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        angleInfo = self.rotationAnimationInterfaceP.getAngleInfoP()
        angle = int((angleInfo.getAngle() + self.slightAngle))
        self.hashtable.put(SmallIntegerSingletonFactory.getInstance().getAt(1), SmallIntegerSingletonFactory.getInstance().getAt(int(AngleFactory.getInstance().getAt(angle).getValue())))
        salvoInterface = self.getPartInterfaceArray()[0]
        salvoInterface.process(layerManager, ((int(angle) + 32768) % 65536 - 32768), ((int(90) + 32768) % 65536 - 32768))
    

    def downgrade(self):
        if self.getLevel() > 1:
            java_super_call(super(UnitLayer, self), "downgrade")
    

    def upgrade(self):
        java_super_call(super(UnitLayer, self), "upgrade")
        self.initRangeHack()
    

    def groundFriction(self):
        from ab.org.allbinary.game.layer.VehicleFrictionProperties import VehicleFrictionProperties
        vehicleFrictionProperties = self.getVehicleProperties().getVehicleFrictionProperties()
        self.getVehicleProperties().getVehicleFrictionProperties().friction(self.getVehicleProperties().getVelocityProperties(), vehicleFrictionProperties.getTireFrictionNominator())
    

    # throws Exception
    @java_hints(reason="str")
    def trackTo(self, reason):
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        waypointBehaviorBase = self.waypointBehaviorBase
        nextUnvisitedPathGeographicMapCellPosition = waypointBehaviorBase.getNextUnvisitedPathGeographicMapCellPosition()
        point = nextUnvisitedPathGeographicMapCellPosition.getMidPoint()
        dx = (self.getXP() + self.getHalfWidth()) - point.getX()
        dy = (self.getYP() + self.getHalfHeight()) - point.getY()
        self.rtsLogHelper.trackTo(self, nextUnvisitedPathGeographicMapCellPosition, dx, dy, reason)
        self.trackToDXY(dx, dy)
    

    # throws Exception
    @java_hints(dx="int", dy="int")
    def trackToDXY(self, dx, dy):
        angleOfTarget = 0
        self.trackToDXYTargetAngle(dx, dy, angleOfTarget)
    

    # throws Exception
    @java_hints(dx="int", dy="int", targetAngle="int")
    def turnTo(self, dx, dy, targetAngle):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.game.layer.SensorActionFactory import SensorActionFactory
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.math.FrameUtil import FrameUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        waypointBehaviorBase = self.waypointBehaviorBase
        nextUnvisitedPathGeographicMapCellPosition = waypointBehaviorBase.getNextUnvisitedPathGeographicMapCellPosition()
        evading = False
        if self.getUnitWaypointBehavior().getSensorAction() is SensorActionFactory.getInstance().EVADE:
            self.rtsLogHelper.evade(self)
            evading = True
            targetAngle = targetAngle + 180 if targetAngle <= 2147483467 else targetAngle - 4294967116
        angleInfo = self.rotationAnimationInterfaceP.getAngleInfoP()
        angle = FrameUtil.getInstance().adjustAngleToFrameAngle(angleInfo.getAngle() - 270)
        self.rtsLogHelper.turnTo(self, dx, dy, angleInfo, angle, self.movementAngle, evading, targetAngle)
        gameKeyEventFactory = GameKeyEventFactory.getInstance()
        if dx == 0 and dy == 0:
            self.rtsLogHelper.doneMoving(self)
            return True
        elif (int(self.movementAngle.getValue())) == angle:
            if dx > 0 and self.movementAngle is self.angleFactory.LEFT:
                self.rtsLogHelper.movingLeft(self)
                return False
            if dx < 0 and self.movementAngle is self.angleFactory.RIGHT:
                self.rtsLogHelper.movingRight(self)
                return False
            if dy > 0 and self.movementAngle is self.angleFactory.UP:
                self.rtsLogHelper.movingUp(self)
                return False
            if dy < 0 and self.movementAngle is self.angleFactory.DOWN:
                self.rtsLogHelper.movingDown(self)
                return False
            self.rtsLogHelper.currentMoveEnded(self)
            if self.movementAngle is self.angleFactory.LEFT or self.movementAngle is self.angleFactory.RIGHT:
                self.handleDeltalY(dx, dy)
            elif self.movementAngle is self.angleFactory.UP or self.movementAngle is self.angleFactory.DOWN:
                self.handleDeltalX(dx, dy)
            return True
        else:
            if nextUnvisitedPathGeographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
                if self.steeringInsideGeographicMapCellPosition is not nextUnvisitedPathGeographicMapCellPosition:
                    if (dx if dx == -2147483648 else abs(dx)) > (dy if dy == -2147483648 else abs(dy)) and dy != 0:
                        self.handleDeltalY(dx, dy)
                    elif dx != 0:
                        self.handleDeltalX(dx, dy)
                    else:
                        self.handleDeltalY(dx, dy)
                deltaAngle2 = self.movementAngle.getValue() - angle
                if deltaAngle2 > 0:
                    self.rtsLogHelper.rotateRight(self)
                    self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.RIGHT))
                else:
                    self.rtsLogHelper.rotateLeft(self)
                    self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.LEFT))
                return True
            else:
                self.rtsLogHelper.noRotation(self)
            return False
    

    @java_hints(dx="int", dy="int")
    def handleDeltalX(self, dx, dy):
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        waypointBehaviorBase = self.waypointBehaviorBase
        nextUnvisitedPathGeographicMapCellPosition = waypointBehaviorBase.getNextUnvisitedPathGeographicMapCellPosition()
        if dx > 0:
            self.movementAngle = self.angleFactory.LEFT
            self.steeringInsideGeographicMapCellPosition = nextUnvisitedPathGeographicMapCellPosition
        else:
            self.movementAngle = self.angleFactory.RIGHT
            self.steeringInsideGeographicMapCellPosition = nextUnvisitedPathGeographicMapCellPosition
        self.rtsLogHelper.handle(self, self.movementAngle)
    

    @java_hints(dx="int", dy="int")
    def handleDeltalY(self, dx, dy):
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        waypointBehaviorBase = self.waypointBehaviorBase
        nextUnvisitedPathGeographicMapCellPosition = waypointBehaviorBase.getNextUnvisitedPathGeographicMapCellPosition()
        if dy > 0:
            self.movementAngle = self.angleFactory.UP
            self.steeringInsideGeographicMapCellPosition = nextUnvisitedPathGeographicMapCellPosition
        else:
            self.movementAngle = self.angleFactory.DOWN
            self.steeringInsideGeographicMapCellPosition = nextUnvisitedPathGeographicMapCellPosition
        self.rtsLogHelper.handle(self, self.movementAngle)
    

    # throws Exception
    @java_hints(dx="int", dy="int", targetAngle="int")
    def trackToDXYTargetAngle(self, dx, dy, targetAngle):
        from ab.org.allbinary.game.layer.SteeringVisitor import SteeringVisitor
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.getUnitWaypointBehavior().getSteeringVisitorList()
        if list_.size() > 0:
            for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                steeringVisitor = list_.get(index)
                anyType = steeringVisitor.visit(self)
                if anyType is None:
                    list_.removeAt(index)
            self.fireOrMove()
        elif not (self.turnTo(dx, dy, targetAngle)):
            self.fireOrMove()
    

    # throws Exception
    def fireOrMove(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        gameKeyEventFactory = GameKeyEventFactory.getInstance()
        if self.getUnitWaypointBehavior().needToMove():
            self.rtsLayer2LogHelper.steeringUp(self)
            if self.showMoreCaptionStates and not (java_predicate(self.captionAnimationHelper, "isShowing")):
                self.captionAnimationHelper.update(UnitLayer.MOVE, self.basicColorFactory.GREEN)
            self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.UP))
        else:
            self.captionAnimationHelper.update(CommonPhoneStrings.getInstance().FIRE, self.basicColorFactory.RED)
            self.rtsLayer2LogHelper.steeringFireOrStop(self)
            self.allStop()
            self.getGameKeyEventList().add(gameKeyEventFactory.getInstanceForKey(self, Canvas.KEY_NUM0))
            TrackingEventHandler.getInstance().fireEvent(self.getTrackingEvent())
    

    def move(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.game.layer.TiledLayerUtil import TiledLayerUtil
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
        try:
            velocityProperties = self.getVehicleProperties().getVelocityProperties()
            velocityXScaled = int(velocityProperties.getVelocityXBasicDecimalP().getScaled())
            velocityYScaled = int(velocityProperties.getVelocityYBasicDecimalP().getScaled())
            self.getUnitWaypointBehavior().move()
            if velocityXScaled != 0 or velocityYScaled != 0:
                self.getUnitWaypointBehavior().setMoving(True)
                geographicMapCompositeInterface = self.allBinaryGameLayerManagerP
                geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
                self.layerPartialCellPositionsUtil.getAllDXY(geographicMapInterface, self, (_jw if [_jw for _jw in (velocityXScaled,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (velocityYScaled,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), UnitLayer.getPartialpositionlist())
                cellPosition = DropCellPositionHistory.getInstance().getCellPositionWithDrop(UnitLayer.getPartialpositionlist())
                if cellPosition is self.cellPositionFactory.NONE:
                    tiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
                    tiledLayerUtil = TiledLayerUtil.getInstance()
                    x = (_jw if [_jw for _jw in (self.x + (_jw if [_jw for _jw in (velocityXScaled,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    y = (_jw if [_jw for _jw in (self.y + (_jw if [_jw for _jw in (velocityYScaled,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    x = tiledLayerUtil.keepOnMapX(tiledLayer, x, self.getWidth())
                    y = tiledLayerUtil.keepOnMapY(tiledLayer, y, self.getHeight())
                    self.setPosition(x, y, self.z)
                else:
                    allbinaryLayer = DropCellPositionHistory.getInstance().getLayerInterface(cellPosition)
                    self.getUnitWaypointBehavior().setMovingFromStopped(False)
                    self.getUnitWaypointBehavior().addBuildingChase(allbinaryLayer, cellPosition)
            if java_predicate(self.getUnitWaypointBehavior(), "isMoving"):
                TrackingEventHandler.getInstance().fireEvent(self.getTrackingEvent())
            else:
                self.getUnitWaypointBehavior().setMovingFromStopped(False)
            if java_predicate(self.getUnitWaypointBehavior(), "isMovingFromStopped") and java_predicate(self, "isVisible"):
                SecondaryPlayerQueueFactory.getInstance().add(self.moveSoundInterface)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "move", e)
    

    def allStop(self):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        velocityProperties = self.getVehicleProperties().getVelocityProperties()
        velocityProperties.getVelocityXBasicDecimalP().setint(0)
        velocityProperties.getVelocityYBasicDecimalP().setint(0)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        if java_predicate(self, "isVisible"):
            java_super_call(super(UnitLayer, self), "paint", graphics)
            viewPosition = self.getViewPosition()
            viewX = viewPosition.getX()
            viewY = viewPosition.getY()
            self.decalAnimation.paintXY(graphics, viewX, viewY)
            self.rangeAnimation.paintXY(graphics, viewX, viewY)
            self.sensorRangeAnimation.paintXY(graphics, viewX, viewY)
            self.damageFloatersPaintableInterface.paint(graphics)
            self.healthBar.paint(graphics)
            self.captionAnimationHelper.paintXY(graphics, viewX, viewY)
            self.pathAnimation.paintXY(graphics, viewX, viewY)
            self.resourceAnimation.paintXY(graphics, viewX, viewY)
    

    # throws Exception
    @java_hints(event="RTSLayerEvent")
    def onBuildingEvent(self, event):
        from ab.org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
        from ab.org.allbinary.game.layer.building.BuildingLayer import BuildingLayer
        buildingLayer = event.getRtsLayer()
        self.getUnitWaypointBehavior().moveAwayFromBuilding(buildingLayer)
    

    def getVehicleProperties(self):
        from ab.org.allbinary.game.layer.VehicleProperties import VehicleProperties
        return self.vehicleProperties
    

    # throws Exception
    @java_hints(damage="int", damageType="int")
    def damage(self, damage, damageType):
        java_super_call(super(UnitLayer, self), "damage", damage, damageType)
        self.damageFloaters.add(damage)
        if damage > 0:
            self.getHealthInterface().damage(damage)
    

    # throws Exception
    @java_hints(damageType="int")
    def getDamage(self, damageType):
        return 0
    

    # throws Exception
    @java_hints(destroyed="bool")
    def setDestroyed(self, destroyed):
        from ab.org.allbinary.ag.weapon.media.audio.ExplosionBasicSound import ExplosionBasicSound
        from ab.org.allbinary.game.layer.building.event.BuildingEventHandler import BuildingEventHandler
        from ab.org.allbinary.game.layer.waypoint.event.WaypointEventHandlerFactory import WaypointEventHandlerFactory
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        self.logUtil.putF(self.commonStrings.START, self, "setDestroyed")
        java_super_call(super(UnitLayer, self), "setDestroyed", destroyed)
        if java_predicate(self, "isDestroyed"):
            WaypointEventHandlerFactory.getInstance(self.getGroupInterface()[0]).removeListener(self.getUnitWaypointBehavior())
            TrackingEventHandler.getInstance().removeListener(self)
            BuildingEventHandler.getInstance().removeListener(self)
            if not (java_predicate(self.getHealthInterface(), "isAlive")):
                damage = self.getHealthInterface().getMaxHealth()
                if damage > 10:
                    SecondaryPlayerQueueFactory.getInstance().add(ExplosionBasicSound.getInstance())
                    if damage < 100:
                        self.shakeListener.onSmallShakeEvent()
                        self.vibration.vibrate(self.duration, 0, 0)
                    elif damage < 1000:
                        self.shakeListener.onMediumShakeEvent()
                        self.vibration.vibrate((_jw if [_jw for _jw in (self.duration * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0, 0)
                    elif damage < 3000:
                        self.shakeListener.onLargeShakeEvent()
                        self.vibration.vibrate((_jw if [_jw for _jw in (self.duration * 4,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0, 0)
    

    def getLoad(self):
        return self.resourceLoad
    

    # throws Exception
    def clearResourceAnimation(self):
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
        self.resourceAnimation = NullIndexedAnimationFactory.getFactoryInstance().getInstance(0)
    

    # throws Exception
    @java_hints(resource="int")
    def setLoad(self, resource):
        if resource > 0:
            self.resourceAnimation = self.initResourceAnimation
        else:
            self.clearResourceAnimation()
        self.resourceLoad = resource
    

    @java_hints(resource="int")
    def addLoad(self, resource):
        self.resourceLoad = (_jw if [_jw for _jw in (self.resourceLoad + resource,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    # throws Exception
    @java_hints(ownerLayer="PathFindingLayerInterface")
    def handleCost(self, ownerLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.capital.event.CapitalEventHandlerFactory import CapitalEventHandlerFactory
        if self.getLoad() > 0:
            self.CAPITAL_EVENT.setValue(self.getLoad())
            CapitalEventHandlerFactory.getInstance(ownerLayer.getGroupInterface()[0]).fireEvent(self.CAPITAL_EVENT)
            self.setLoad(0)
    

    def createHudPaintable(self):
        from ab.org.allbinary.game.layer.RTSLayerHudPaintable import RTSLayerHudPaintable
        from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable
        rtsLayerHudPaintable = RTSLayerHudPaintable.getInstance()
        rtsLayerHudPaintable.setBasicColorP(self.allBinaryGameLayerManagerP.getForegroundBasicColor())
        rtsLayerHudPaintable.setRtsLayer(self)
        return rtsLayerHudPaintable
    

    def getHudPaintable(self):
        from ab.org.allbinary.game.layer.RTSLayerHudPaintable import RTSLayerHudPaintable
        from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable
        rtsLayerHudPaintable = RTSLayerHudPaintable.getInstance()
        return rtsLayerHudPaintable
    

    def getType(self):
        return 1
    

    @staticmethod
    def getStaticType():
        return 1
    

    def getUnitWaypointBehavior(self):
        return self.getWaypointBehavior()
    

    def getTrackingEvent(self):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        return self.trackingEvent
    

    def getCaptionAnimationHelper(self):
        from ab.org.allbinary.animation.caption.CaptionAnimationHelperBase import CaptionAnimationHelperBase
        return self.captionAnimationHelper
    

    def isSelfUpgradeable(self):
        return False
    

    def getMaxResourceLoad(self):
        return self.maxResourceLoad
    

    @staticmethod
    def getPartialpositionlist():
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return UnitLayer.partialPositionList
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.ag.weapon.media.audio.ExplosionBasicSound import ExplosionBasicSound
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
# from org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
# from org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
# from org.allbinary.animation.RotationAnimation import RotationAnimation
# from org.allbinary.animation.caption.CaptionAnimationHelper import CaptionAnimationHelper
# from org.allbinary.animation.caption.CaptionAnimationHelperBase import CaptionAnimationHelperBase
# from org.allbinary.animation.vector.AdjustedCircleAnimation import AdjustedCircleAnimation
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.game.combat.damage.DamageFloaters import DamageFloaters
# from org.allbinary.game.combat.damage.PtsDamageFloaters import PtsDamageFloaters
# from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
# from org.allbinary.game.health.Health import Health
# from org.allbinary.game.health.HealthBar import HealthBar
# from org.allbinary.game.health.HealthBarTwodAnimation import HealthBarTwodAnimation
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.input.event.GameKeyEventUtil import GameKeyEventUtil
# from org.allbinary.game.input.form.VisibleCellPositionsSingleton import VisibleCellPositionsSingleton
# from org.allbinary.game.input.form.WaypointRTSFormInput import WaypointRTSFormInput
# from org.allbinary.game.layer.AdvancedRTSProperties import AdvancedRTSProperties
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.layer.LayerCaptionResources import LayerCaptionResources
# from org.allbinary.game.layer.LinePathRelativeAnimation import LinePathRelativeAnimation
# from org.allbinary.game.layer.PathAnimation import PathAnimation
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.RTSLayer2LogHelper import RTSLayer2LogHelper
# from org.allbinary.game.layer.RTSLayer2SelectedLogHelper import RTSLayer2SelectedLogHelper
# from org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
# from org.allbinary.game.layer.RTSLayerHudPaintable import RTSLayerHudPaintable
# from org.allbinary.game.layer.RTSLayerLogHelper import RTSLayerLogHelper
# from org.allbinary.game.layer.RTSLayerSelectedLogHelper import RTSLayerSelectedLogHelper
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable
# from org.allbinary.game.layer.SensorActionFactory import SensorActionFactory
# from org.allbinary.game.layer.SteeringVisitor import SteeringVisitor
# from org.allbinary.game.layer.TiledLayerUtil import TiledLayerUtil
# from org.allbinary.game.layer.VehicleFrictionProperties import VehicleFrictionProperties
# from org.allbinary.game.layer.VehicleProperties import VehicleProperties
# from org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
# from org.allbinary.game.layer.building.BuildingLayer import BuildingLayer
# from org.allbinary.game.layer.building.event.BuildingEventHandler import BuildingEventHandler
# from org.allbinary.game.layer.capital.event.CapitalEvent import CapitalEvent
# from org.allbinary.game.layer.capital.event.CapitalEventHandlerFactory import CapitalEventHandlerFactory
# from org.allbinary.game.layer.geographic.map.LayerPartialCellPositionsUtil import LayerPartialCellPositionsUtil
# from org.allbinary.game.layer.special.SpecialDownGameInputProcessor import SpecialDownGameInputProcessor
# from org.allbinary.game.layer.special.SpecialFireGameInputProcessor import SpecialFireGameInputProcessor
# from org.allbinary.game.layer.special.SpecialLeftGameInputProcessor import SpecialLeftGameInputProcessor
# from org.allbinary.game.layer.special.SpecialRightGameInputProcessor import SpecialRightGameInputProcessor
# from org.allbinary.game.layer.special.SpecialUpGameInputProcessor import SpecialUpGameInputProcessor
# from org.allbinary.game.layer.waypoint.MultipassNoCacheWaypoint import MultipassNoCacheWaypoint
# from org.allbinary.game.layer.waypoint.NoCacheWaypoint import NoCacheWaypoint
# from org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
# from org.allbinary.game.layer.waypoint.event.WaypointEventHandlerFactory import WaypointEventHandlerFactory
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
# from org.allbinary.game.part.weapon.SalvoInterface import SalvoInterface
# from org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
# from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
# from org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
# from org.allbinary.graphics.CellPositionFactory import CellPositionFactory
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.layer.Layer import Layer
# from org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.math.FrameUtil import FrameUtil
# from org.allbinary.math.LayerDistanceUtil import LayerDistanceUtil
# from org.allbinary.math.NamedAngle import NamedAngle
# from org.allbinary.media.audio.AttackSound import AttackSound
# from org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
# from org.allbinary.media.audio.Sound import Sound
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListS import BasicArrayListS
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


def _UnitLayer_partialPositionList():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
    return BasicArrayListS(4)

lazy_static(UnitLayer, "partialPositionList", _UnitLayer_partialPositionList)

