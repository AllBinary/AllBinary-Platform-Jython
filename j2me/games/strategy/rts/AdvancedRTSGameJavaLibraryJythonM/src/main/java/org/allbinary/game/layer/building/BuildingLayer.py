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
# package org.allbinary.game.layer.building

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
from ab.org.allbinary.animation.RotationAnimationInterfaceCompositeInterface import RotationAnimationInterfaceCompositeInterface
from ab.org.allbinary.game.tracking.TrackingEventListenerInterface import TrackingEventListenerInterface


@java_inherited_overloads
class BuildingLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AdvancedRTSGameLayer, RotationAnimationInterfaceCompositeInterface, TrackingEventListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("buildingLevelCost", 0)
        vars(self).setdefault("productivity", 0)
        vars(self).setdefault("efficiency", 0)
        vars(self).setdefault("efficiencyPerLevel", 0)
        vars(self).setdefault("trackingEvent", None)
        vars(self).setdefault("damageFloaters", None)
        vars(self).setdefault("damageFloatersPaintableInterface", None)
        vars(self).setdefault("healthBar", None)
        vars(self).setdefault("pathsHashtable", None)
        vars(self).setdefault("local", False)
        vars(self).setdefault("timeDelayHelper", None)

    def _init_fields(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        if "buildingLevelCost" not in vars(self): self.buildingLevelCost = 0
        if "productivity" not in vars(self): self.productivity = 0
        if "efficiency" not in vars(self): self.efficiency = 0
        if "efficiencyPerLevel" not in vars(self): self.efficiencyPerLevel = 0
        if "trackingEvent" not in vars(self): self.trackingEvent = None
        if "damageFloaters" not in vars(self): self.damageFloaters = None
        if "damageFloatersPaintableInterface" not in vars(self): self.damageFloatersPaintableInterface = None
        if "healthBar" not in vars(self): self.healthBar = None
        if "pathsHashtable" not in vars(self): self.pathsHashtable = None
        if "local" not in vars(self): self.local = False
        self.timeDelayHelper = TimeDelayHelper(3000)
    

    # throws Exception
    @staticmethod
    def createSimulated():
        from ab.org.allbinary.game.layer.building.SimulatedBuildingPropertiesFactory import SimulatedBuildingPropertiesFactory
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
        from ab.org.allbinary.game.identification.GroupFactory import GroupFactory
        from ab.org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
        from ab.org.allbinary.game.layer.AdvancedRTSProperties import AdvancedRTSProperties
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        nullAnimationInterfaceFactoryInterface = NullAnimationFactory.getFactoryInstance()
        nullIndexedAnimationInterfaceFactoryInterface = NullIndexedAnimationFactory.getFactoryInstance()
        return BuildingLayer(RemoteInfo.REMOTE_INFO, SimulatedBuildingPropertiesFactory.getInstance(), AdvancedRTSProperties.createPropertiesSimulated(), GroupFactory.getInstance().NULL_GROUP_ARRAY, StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING, Health.NULL_HEALTH, NullRTSFormInputFactory.getInstance(), nullAnimationInterfaceFactoryInterface, nullIndexedAnimationInterfaceFactoryInterface, nullAnimationInterfaceFactoryInterface, nullAnimationInterfaceFactoryInterface, nullIndexedAnimationInterfaceFactoryInterface, NullIndexedAnimationFactory.getFactoryInstance(), RectangleFactory.SINGLETON, 0, 0)
    

    @java_hints(remoteInfo="RemoteInfo", buildingPropertiesFactory="BuildingPropertiesFactory", advancedRTSProperties="AdvancedRTSProperties", groupInterface="list[Group]", rootName="str", name="str", healthInterface="Health", rtsFormInput="RTSFormInput", animationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", emptyAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", baseAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", buildAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", verticleBuildAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", proceduralAnimationInterfaceFactoryInterface="ProceduralAnimationInterfaceFactoryInterface", rectangle="Rectangle", x="int", y="int")
    def __init__(self, remoteInfo, buildingPropertiesFactory, advancedRTSProperties, groupInterface, rootName, name, healthInterface, rtsFormInput, animationInterfaceFactoryInterface, emptyAnimationInterfaceFactoryInterface, baseAnimationInterfaceFactoryInterface, buildAnimationInterfaceFactoryInterface, verticleBuildAnimationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y):
        BuildingLayer._java_defaults(self)
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        from ab.org.allbinary.game.layer.AdvancedRTSProperties import AdvancedRTSProperties
        from ab.org.allbinary.game.layer.CollidableRTSBehavior import CollidableRTSBehavior
        from ab.org.allbinary.game.layer.waypoint.Waypoint import Waypoint
        from ab.org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        super(BuildingLayer, self).__init__(remoteInfo, NullPathFindingLayer.NULL_PATH_FINDING_LAYER, advancedRTSProperties, groupInterface, rootName, name, healthInterface, rtsFormInput, animationInterfaceFactoryInterface, emptyAnimationInterfaceFactoryInterface, baseAnimationInterfaceFactoryInterface, buildAnimationInterfaceFactoryInterface, verticleBuildAnimationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y, TileLayerPositionIntoViewPosition())
        BuildingLayer._init_fields(self)
        self.setCollidableInferface(CollidableRTSBehavior(True))
        self.getWaypointBehavior().setWaypoint(Waypoint(self, SelectSound.getInstance()))
        self.damageFloaters = buildingPropertiesFactory.getDamageFloaters(self)
        self.damageFloatersPaintableInterface = buildingPropertiesFactory.damageFloatersPaintableInterface
        self.healthBar = buildingPropertiesFactory.getHealthBar(self)
        self.pathsHashtable = buildingPropertiesFactory.getHashtable()
        self.setMaxLevel(30)
        self.setProductivity(1)
        self.setEfficiency(self.calculateEfficiency())
        self.efficiencyPerLevel = buildingPropertiesFactory.getEfficiencyPerLevel(self)
        self.efficiency = self.efficiencyPerLevel
        self.generateMoveOutOfBuildAreaPaths()
        self.trackingEvent = buildingPropertiesFactory.getTrackingEvent(self)
    

    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface")
    def initVisibility(self, rtsPlayerLayerInterface):
        from ab.org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        advancedRTSPlayerLayerInterface = rtsPlayerLayerInterface
        if java_predicate(advancedRTSPlayerLayerInterface, "isLocalPlayer"):
            self.local = True
            self.addVisibility()
        else:
            self.local = False
        java_super_call(super(BuildingLayer, self), "initVisibility", rtsPlayerLayerInterface)
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface")
    def construct(self, rtsPlayerLayerInterface):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        java_super_call(super(BuildingLayer, self), "construct", rtsPlayerLayerInterface)
        TrackingEventHandler.getInstance().addListenerInterface(self)
    

    @java_hints(trackingEvent="TrackingEvent")
    def onMovement(self, trackingEvent):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        try:
            layerInterface = trackingEvent.getLayerInterface()
            if layerInterface.getGroupInterface()[0] != self.getGroupInterface()[0]:
                layerInterface.onMovementFound(self.trackingEvent)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onMovement", e)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processBuiltTick(self, allBinaryLayerManager):
        from ab.org.allbinary.ag.weapon.media.audio.ExplosionBasicSound import ExplosionBasicSound
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        if java_predicate(self.getHealthInterface(), "isDamaged"):
            self.setAnimationInterface(self.destroyAnimationInterface)
        if not (java_predicate(self.getHealthInterface(), "isAlive")):
            if java_predicate(self, "isReadyForExplosion"):
                currentFrame = self.destroyAnimationInterface.getFrame()
                size = self.destroyAnimationInterface.getSize() - 1
                if currentFrame == size and not (java_predicate(self.timeDelayHelper, "isTimeTNT")):
                    if not (java_predicate(self.getHealthInterface(), "isAlive")):
                        self.setDestroyed(True)
                else:
                    self.destroyAnimationInterface.nextFrame()
            else:
                self.setAnimationInterface(self.destroyAnimationInterface)
                SecondaryPlayerQueueFactory.getInstance().add(ExplosionBasicSound.getInstance())
                self.shakeListener.onSmallShakeEvent()
                self.vibration.vibrate(self.duration, 0, 0)
                self.timeDelayHelper.setStartTimeTNT()
                self.setReadyForExplosion(True)
        else:
            java_super_call(super(BuildingLayer, self), "processBuiltTick", allBinaryLayerManager)
        self.indexedButShouldBeRotationAnimationInterface.nextFrame()
    

    def calculateEfficiency(self):
        return self.efficiencyPerLevel
    

    def getCost(self):
        from ab.org.allbinary.game.layer.RTSLayerUtil import RTSLayerUtil
        total = RTSLayerUtil.getInstance().getCostExponential(int((self.getLevel() * self.getBuildingLevelCost())))
        return (_jw if [_jw for _jw in (total,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getDowngradeCost(self):
        from ab.org.allbinary.game.layer.RTSLayerUtil import RTSLayerUtil
        downgradeCost = RTSLayerUtil.getInstance().getCostExponential(int(((self.getLevel() - 1) * self.getBuildingLevelCost())))
        self.logUtil.putF("Cost: " + unicode(downgradeCost), self, "getDowngradeCost")
        return java_idiv((_jw if [_jw for _jw in ((_jw if [_jw for _jw in (downgradeCost,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) * 9,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 10)
    

    def getUpgradeCost(self):
        from ab.org.allbinary.game.layer.RTSLayerUtil import RTSLayerUtil
        upgradeCost = RTSLayerUtil.getInstance().getCostExponential(int(((self.getLevel() + 1) * self.getBuildingLevelCost())))
        return (_jw if [_jw for _jw in (upgradeCost,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def downgrade(self):
        java_super_call(super(BuildingLayer, self), "downgrade")
        self.setProductivity((_jw if [_jw for _jw in (self.getProductivity() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.setEfficiency((_jw if [_jw for _jw in (self.getEfficiency() - self.calculateEfficiency(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.getHealthInterface().setMaxHealth(self.getHealthInterface().getMaxHealth() - ((self.getLevel() + 1) * 100))
    

    def upgrade(self):
        java_super_call(super(BuildingLayer, self), "upgrade")
        self.setProductivity((_jw if [_jw for _jw in (self.getProductivity() + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.setEfficiency((_jw if [_jw for _jw in (self.getEfficiency() + self.calculateEfficiency(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.getHealthInterface().setMaxHealth(self.getHealthInterface().getMaxHealth() + (self.getLevel() * 100))
    

    def getBuildingLevelCost(self):
        return self.buildingLevelCost
    

    @java_hints(buildingLevelCost="int")
    def setBuildingLevelCost(self, buildingLevelCost):
        self.buildingLevelCost = buildingLevelCost
    

    def getProductivity(self):
        return self.productivity
    

    @java_hints(productivity="int")
    def setProductivity(self, productivity):
        self.productivity = productivity
    

    def getEfficiency(self):
        return self.efficiency
    

    @java_hints(efficiency="int")
    def setEfficiency(self, efficiency):
        self.efficiency = efficiency
    

    # throws Exception
    def generateMoveOutOfBuildAreaPaths(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapDirectionUtil import GeographicMapDirectionUtil
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        occupyList = self.geographicMapCellPositionAreaBase.getOccupyingGeographicMapCellPositionList()
        surroundList = self.geographicMapCellPositionAreaBase.getSurroundingGeographicMapCellPositionList()
        NO_DIRECTION = DirectionFactory.getInstance().NO_DIRECTION
        geographicMapDirectionUtil = GeographicMapDirectionUtil.getInstance()
        pathsList = None
        occupyGeographicMapCellPosition = None
        surroundGeographicMapCellPosition = None
        list_ = None
        for index2 in range((_jw if [_jw for _jw in (occupyList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            pathsList = BasicArrayListD()
            occupyGeographicMapCellPosition = occupyList.get(index2)
            for index in range((_jw if [_jw for _jw in (surroundList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                surroundGeographicMapCellPosition = surroundList.get(index)
                if geographicMapDirectionUtil.getEightDirectionFromCellPositionToAdjacentCellPosition(surroundGeographicMapCellPosition, occupyGeographicMapCellPosition) is not NO_DIRECTION:
                    list_ = BasicArrayListS(1)
                    list_.add(surroundGeographicMapCellPosition)
                    pathsList.add(list_)
            self.pathsHashtable.put(occupyGeographicMapCellPosition, pathsList)
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getMoveOutOfBuildAreaPath(self, geographicMapCellPosition):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pathsList = self.pathsHashtable.get(geographicMapCellPosition)
        return pathsList
    

    def getEndGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.geographicMapCellPositionAreaBase.getSurroundingGeographicMapCellPositionList()
    

    def shouldHandleStartSameAsEnd(self):
        return False
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        if java_predicate(self, "isVisible"):
            java_super_call(super(BuildingLayer, self), "paint", graphics)
            self.damageFloatersPaintableInterface.paint(graphics)
            self.healthBar.paint(graphics)
    

    # throws Exception
    @java_hints(damage="int", damageType="int")
    def damage(self, damage, damageType):
        java_super_call(super(BuildingLayer, self), "damage", damage, damageType)
        self.damageFloaters.add(damage)
        if damage > 0:
            self.getHealthInterface().damage(damage)
    

    # throws Exception
    @java_hints(damageType="int")
    def getDamage(self, damageType):
        return 0
    

    def addVisibility(self):
        from ab.org.allbinary.game.input.form.VisibleCellPositionsSingleton import VisibleCellPositionsSingleton
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
        geographicMapCellPositionArea = self.geographicMapCellPositionAreaBase
        occupyList = geographicMapCellPositionArea.getOccupyingGeographicMapCellPositionList()
        VisibleCellPositionsSingleton.getInstance().addStationaryCellPositions(occupyList)
        surroundList = geographicMapCellPositionArea.getSurroundingGeographicMapCellPositionList()
        VisibleCellPositionsSingleton.getInstance().addStationaryCellPositions(surroundList)
    

    def removeVisibility(self):
        from ab.org.allbinary.game.input.form.VisibleCellPositionsSingleton import VisibleCellPositionsSingleton
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        occupyList = self.geographicMapCellPositionAreaBase.getOccupyingGeographicMapCellPositionList()
        VisibleCellPositionsSingleton.getInstance().removeStationaryCellPositions(occupyList)
        surroundList = self.geographicMapCellPositionAreaBase.getSurroundingGeographicMapCellPositionList()
        VisibleCellPositionsSingleton.getInstance().removeStationaryCellPositions(surroundList)
    

    # throws Exception
    @java_hints(destroyed="bool")
    def setDestroyed(self, destroyed):
        from ab.org.allbinary.ag.weapon.media.audio.ExplosionBasicSound import ExplosionBasicSound
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        from ab.org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
        java_super_call(super(BuildingLayer, self), "setDestroyed", destroyed)
        if java_predicate(self, "isDestroyed"):
            DropCellPositionHistory.getInstance().removeAll(self)
            TrackingEventHandler.getInstance().removeListener(self)
            if self.local:
                self.removeVisibility()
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
    

    def createHudPaintable(self):
        from ab.org.allbinary.game.layer.building.BuildingInfoHudPaintable import BuildingInfoHudPaintable
        from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable
        buildingInfoHudPaintable = BuildingInfoHudPaintable.getInstance()
        buildingInfoHudPaintable.setBasicColorP(self.allBinaryGameLayerManagerP.getForegroundBasicColor())
        buildingInfoHudPaintable.setRtsLayer(self)
        return buildingInfoHudPaintable
    

    def getHudPaintable(self):
        from ab.org.allbinary.game.layer.building.BuildingInfoHudPaintable import BuildingInfoHudPaintable
        from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable
        buildingInfoHudPaintable = BuildingInfoHudPaintable.getInstance()
        return buildingInfoHudPaintable
    

    def getType(self):
        return BuildingLayer.getStaticType()
    

    @staticmethod
    def getStaticType():
        return 2
    

    def getRotationAnimationInterface(self):
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        return java_super_call(super(BuildingLayer, self), "getRotationAnimationInterface")
    

    @java_hints(index="int")
    def setFrame(self, index):
        java_super_call(super(BuildingLayer, self), "setFrame", index)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.ag.weapon.media.audio.ExplosionBasicSound import ExplosionBasicSound
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
# from org.allbinary.game.identification.GroupFactory import GroupFactory
# from org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
# from org.allbinary.game.input.form.RTSFormInput import RTSFormInput
# from org.allbinary.game.input.form.VisibleCellPositionsSingleton import VisibleCellPositionsSingleton
# from org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface import AdvancedRTSPlayerLayerInterface
# from org.allbinary.game.layer.AdvancedRTSProperties import AdvancedRTSProperties
# from org.allbinary.game.layer.CollidableRTSBehavior import CollidableRTSBehavior
# from org.allbinary.game.layer.RTSLayerUtil import RTSLayerUtil
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable
# from org.allbinary.game.layer.waypoint.Waypoint import Waypoint
# from org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
# from org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.game.combat.damage.DamageFloaters import DamageFloaters
# from org.allbinary.game.health.Health import Health
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
# from org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
# from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
# from org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
# from org.allbinary.media.audio.SelectSound import SelectSound
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapDirectionUtil import GeographicMapDirectionUtil
# from org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayListS import BasicArrayListS
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.animation.RotationAnimation import RotationAnimation


