# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.multiplayer.layer.MultiPlayerGameLayer import MultiPlayerGameLayer
from ab.org.allbinary.game.input.GameInputInterface import GameInputInterface
from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
from ab.org.allbinary.game.tick.TickableInterface import TickableInterface
from ab.org.allbinary.game.layer.RTSInterface import RTSInterface
from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface


@java_inherited_overloads
class RTSLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(MultiPlayerGameLayer, TickableInterface, GameInputInterface, GameKeyEventSourceInterface, RTSInterface, PathFindingLayerInterface))
    id = 0
    MAIN_INDEX = 0
    SECONDARY_INDEX = 1
    def _java_defaults(self):
        vars(self).setdefault("debug", False)
        vars(self).setdefault("showMoreCaptionStates", False)
        vars(self).setdefault("inputProcessorArray", None)
        vars(self).setdefault("rtsLayer2LogHelper", None)
        vars(self).setdefault("waypointLogHelperP", None)
        vars(self).setdefault("waypoint2LogHelperP", None)
        vars(self).setdefault("waypointRunnableLogHelperP", None)
        vars(self).setdefault("rtsFormInput", None)
        vars(self).setdefault("verticleBuildAnimationInterface", None)
        vars(self).setdefault("rangeAnimation", None)
        vars(self).setdefault("initRangeAnimation", None)
        vars(self).setdefault("sensorRangeAnimation", None)
        vars(self).setdefault("initSensorRangeAnimation", None)
        vars(self).setdefault("baseAnimationInterface", None)
        vars(self).setdefault("buildFrameTimeHelper", None)
        vars(self).setdefault("buildAnimationInterface", None)
        vars(self).setdefault("animationInterface", None)
        vars(self).setdefault("initAnimationInterface", None)
        vars(self).setdefault("indexedButShouldBeRotationAnimationInterface", None)
        vars(self).setdefault("emptyAnimationInterface", None)
        vars(self).setdefault("destroyAnimationInterface", None)
        vars(self).setdefault("fireTimeHelper", None)
        vars(self).setdefault("rootName", None)
        vars(self).setdefault("hashtable", None)
        vars(self).setdefault("BUILD_VALUE", 0)
        vars(self).setdefault("geographicMapCellPositionAreaBase", None)
        vars(self).setdefault("healthInterface", None)
        vars(self).setdefault("level", 0)
        vars(self).setdefault("maxLevel", 0)
        vars(self).setdefault("hackVerticleBuild", 0)
        vars(self).setdefault("slightAngle", 0)
        vars(self).setdefault("percentCompleteP", 0)
        vars(self).setdefault("destroyed", False)
        vars(self).setdefault("selected", False)
        vars(self).setdefault("rtsLayerUtil", None)
        vars(self).setdefault("layerDistanceUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.input.GameInputProcessor import GameInputProcessor
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.game.layer.waypoint.Waypoint2LogHelper import Waypoint2LogHelper
        from ab.org.allbinary.game.layer.waypoint.WaypointLogHelper import WaypointLogHelper
        from ab.org.allbinary.game.layer.waypoint.WaypointRunnableLogHelper import WaypointRunnableLogHelper
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.math.LayerDistanceUtil import LayerDistanceUtil
        self.debug = True
        self.showMoreCaptionStates = self.debug
        self.inputProcessorArray = [None] * (InputFactory.getInstance().MAX)
        self.rtsLayer2LogHelper = RTSLayer2LogHelper.getInstance()
        self.waypointLogHelperP = WaypointLogHelper.getInstance()
        self.waypoint2LogHelperP = Waypoint2LogHelper.getInstance()
        self.waypointRunnableLogHelperP = WaypointRunnableLogHelper.getInstance()
        if "rtsFormInput" not in vars(self): self.rtsFormInput = None
        if "verticleBuildAnimationInterface" not in vars(self): self.verticleBuildAnimationInterface = None
        if "rangeAnimation" not in vars(self): self.rangeAnimation = None
        if "initRangeAnimation" not in vars(self): self.initRangeAnimation = None
        if "sensorRangeAnimation" not in vars(self): self.sensorRangeAnimation = None
        if "initSensorRangeAnimation" not in vars(self): self.initSensorRangeAnimation = None
        if "baseAnimationInterface" not in vars(self): self.baseAnimationInterface = None
        self.buildFrameTimeHelper = TimeDelayHelper(50)
        if "buildAnimationInterface" not in vars(self): self.buildAnimationInterface = None
        if "animationInterface" not in vars(self): self.animationInterface = None
        if "initAnimationInterface" not in vars(self): self.initAnimationInterface = None
        if "indexedButShouldBeRotationAnimationInterface" not in vars(self): self.indexedButShouldBeRotationAnimationInterface = None
        if "emptyAnimationInterface" not in vars(self): self.emptyAnimationInterface = None
        if "destroyAnimationInterface" not in vars(self): self.destroyAnimationInterface = None
        self.fireTimeHelper = TimeDelayHelper(700)
        if "rootName" not in vars(self): self.rootName = None
        self.hashtable = StdUtil.getInstance().createHashtable()
        self.BUILD_VALUE = 63
        if "geographicMapCellPositionAreaBase" not in vars(self): self.geographicMapCellPositionAreaBase = None
        self.healthInterface = Health.NULL_HEALTH
        self.level = 1
        self.maxLevel = 1
        self.hackVerticleBuild = self.BUILD_VALUE
        self.slightAngle = 0
        if "percentCompleteP" not in vars(self): self.percentCompleteP = 0
        self.destroyed = False
        self.selected = False
        self.rtsLayerUtil = RTSLayerUtil.getInstance()
        self.layerDistanceUtil = LayerDistanceUtil.getInstance()
    

    # throws Exception
    @staticmethod
    @java_hints(remoteInfo="RemoteInfo")
    def createSimulatedInstance(remoteInfo):
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.identification.GroupFactory import GroupFactory
        from ab.org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
        from ab.org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        nullAnimationInterfaceFactoryInterface = NullAnimationFactory.getFactoryInstance()
        nullIndexedAnimationInterfaceFactoryInterface = NullIndexedAnimationFactory.getFactoryInstance()
        return RTSLayer(RemoteInfo.REMOTE_INFO, GroupFactory.getInstance().NULL_GROUP_ARRAY, StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING, Health.NULL_HEALTH, NullRTSFormInputFactory.getInstance(), nullAnimationInterfaceFactoryInterface, nullIndexedAnimationInterfaceFactoryInterface, nullAnimationInterfaceFactoryInterface, nullAnimationInterfaceFactoryInterface, nullIndexedAnimationInterfaceFactoryInterface, NullIndexedAnimationFactory.getFactoryInstance(), RectangleFactory.SINGLETON, 0, 0, TileLayerPositionIntoViewPosition())
    

    @java_hints(remoteInfo="RemoteInfo", groupInterface="list[Group]", rootName="str", name="str", healthInterface="Health", rtsFormInput="RTSFormInput", animationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", emptyAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", baseAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", buildAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", verticleBuildAnimationInterfaceFactoryInterface="AnimationInterfaceFactoryInterface", proceduralAnimationInterfaceFactoryInterface="ProceduralAnimationInterfaceFactoryInterface", rectangle="Rectangle", x="int", y="int", viewPosition="ViewPositionBase")
    def __init__(self, remoteInfo, groupInterface, rootName, name, healthInterface, rtsFormInput, animationInterfaceFactoryInterface, emptyAnimationInterfaceFactoryInterface, baseAnimationInterfaceFactoryInterface, buildAnimationInterfaceFactoryInterface, verticleBuildAnimationInterfaceFactoryInterface, proceduralAnimationInterfaceFactoryInterface, rectangle, x, y, viewPosition):
        RTSLayer._java_defaults(self)
        from ab.org.allbinary.game.layer.GeographicMapCellPositionArea import GeographicMapCellPositionArea
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(RTSLayer, self).__init__(remoteInfo, groupInterface, name, rectangle, viewPosition)
        RTSLayer._init_fields(self)
        self.initInputProcessors()
        self.rootName = rootName
        self.healthInterface = healthInterface
        self.rtsFormInput = rtsFormInput
        self.setPosition(x, y, self.z)
        self.verticleBuildAnimationInterface = verticleBuildAnimationInterfaceFactoryInterface.getInstance(0)
        self.buildAnimationInterface = buildAnimationInterfaceFactoryInterface.getInstance(0)
        self.baseAnimationInterface = baseAnimationInterfaceFactoryInterface.getInstance(0)
        self.emptyAnimationInterface = emptyAnimationInterfaceFactoryInterface.getInstance(0)
        self.indexedButShouldBeRotationAnimationInterface = animationInterfaceFactoryInterface.getInstance(0)
        self.initAnimationInterface = self.indexedButShouldBeRotationAnimationInterface
        self.destroyAnimationInterface = proceduralAnimationInterfaceFactoryInterface.getInstanceAnimation(self.indexedButShouldBeRotationAnimationInterface)
        animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
        self.rangeAnimation = animation
        self.initRangeAnimation = animation
        self.sensorRangeAnimation = animation
        self.initSensorRangeAnimation = animation
        self.animationInterface = self.initAnimationInterface
        self.geographicMapCellPositionAreaBase = GeographicMapCellPositionArea(self)
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        java_super_call(super(RTSLayer, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
        geographicMapCompositeInterface = self.allBinaryGameLayerManagerP
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        tiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        viewPosition2 = self.getViewPosition()
        viewPosition2.setTiledLayer(tiledLayer)
        self.updateWaypointBehavior(geographicMapInterface)
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap")
    def updateWaypointBehavior(self, geographicMapInterface):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        self.geographicMapCellPositionAreaBase.update(geographicMapInterface)
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface")
    def construct(self, rtsPlayerLayerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.view.event.ViewPositionEventHandler import ViewPositionEventHandler
        ViewPositionEventHandler.getInstance().addListener(self)
        self.animationInterface = self.buildAnimationInterface
        self.hackVerticleBuild = 0
    

    def select(self):
        self.rangeAnimation = self.initRangeAnimation
        self.sensorRangeAnimation = self.initSensorRangeAnimation
        self.setSelected(True)
    

    def deselect(self):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
        self.rangeAnimation = animation
        self.sensorRangeAnimation = animation
        self.setSelected(False)
    

    @java_hints(selected="bool")
    def setSelected(self, selected):
        self.selected = selected
    

    def isSelected(self):
        return self.selected
    

    def getPercentComplete(self):
        return self.percentCompleteP
    

    def getScrollSelectionForm(self):
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        return ScrollSelectionForm.getNullScrollSelectionForm()
    

    def initInputProcessors(self):
        from ab.org.allbinary.game.input.GameInputProcessorUtil import GameInputProcessorUtil
        GameInputProcessorUtil.init(self.inputProcessorArray)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processBuiltTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.animationInterface = self.indexedButShouldBeRotationAnimationInterface
    

    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        try:
            if java_predicate(self, "isCompleted"):
                self.processBuiltTick(allBinaryLayerManager)
            else:
                self.build()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "processTick", e)
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def processInput(self, layerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    def reload(self):
        pass
    

    @java_hints(trackingEvent="TrackingEvent")
    def onMovement(self, trackingEvent):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        pass
    

    # throws Exception
    @java_hints(trackingEvent="TrackingEvent")
    def onMovementFound(self, trackingEvent):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        pass
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        java_super_call(super(RTSLayer, self), "paintFirst", graphics)
        viewPosition = self.getViewPosition()
        viewX = viewPosition.getX()
        viewY = viewPosition.getY()
        self.getAnimationInterface().paintXY(graphics, viewX, viewY)
    

    # throws Exception
    @java_hints(damage="int", damageType="int")
    def damage(self, damage, damageType):
        pass
    

    def getSourceId(self):
        return RTSLayer.id
    

    def downgrade(self):
        self.rtsLayerUtil.downgrade(self)
    

    def upgrade(self):
        self.rtsLayerUtil.upgrade(self)
    

    def isCompleted(self):
        if self.hackVerticleBuild < self.BUILD_VALUE:
            return False
        else:
            return True
    

    # throws Exception
    def build(self):
        if java_predicate(self.buildFrameTimeHelper, "isTimeTNT"):
            self.animationInterface = self.buildAnimationInterface
            self.verticleBuildAnimationInterface.nextFrame()
            self.hackVerticleBuild = self.hackVerticleBuild + 1 if self.hackVerticleBuild != 2147483647 else -2147483648
        self.percentCompleteP = java_idiv((_jw if [_jw for _jw in (100 * self.hackVerticleBuild,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.BUILD_VALUE)
        self.getHudPaintable().updateInfo()
    

    def isSelfUpgradeable(self):
        return True
    

    def getCost(self):
        return self.rtsLayerUtil.getCost(self)
    

    def getDowngradeCost(self):
        return self.rtsLayerUtil.getDowngradeCost(self)
    

    def getUpgradeCost(self):
        return self.rtsLayerUtil.getUpgradeCost(self)
    

    def isUpgradeable(self):
        if self.getLevel() < self.getMaxLevel():
            return True
        else:
            return False
    

    def isDowngradeable(self):
        if self.getLevel() > 1:
            return True
        else:
            return False
    

    def getLevel(self):
        return self.level
    

    @java_hints(level="int")
    def setLevel(self, level):
        self.level = level
    

    def getVerticleBuildAnimationInterface(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.verticleBuildAnimationInterface
    

    def getAnimationInterface(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animationInterface
    

    @java_hints(animationInterface="Animation")
    def setAnimationInterface(self, animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        self.animationInterface = animationInterface
    

    # throws Exception
    @java_hints(targetGameLayer="PathFindingLayerInterface")
    def setTarget(self, targetGameLayer):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        anotherTargetDistance = self.layerDistanceUtil.getDistance(self, targetGameLayer)
        waypointBehaviorBase = self.getWaypointBehavior()
        waypointBehaviorBase.setTargetWithDistance(targetGameLayer, anotherTargetDistance)
    

    def createHudPaintable(self):
        raise RuntimeError()
    

    def getHudPaintable(self):
        raise RuntimeError()
    

    def getMaxLevel(self):
        return self.maxLevel
    

    @java_hints(maxLevel="int")
    def setMaxLevel(self, maxLevel):
        self.maxLevel = maxLevel
    

    def getHealthInterface(self):
        from ab.org.allbinary.game.health.Health import Health
        return self.healthInterface
    

    @java_hints(healthInterface="Health")
    def setHealthInterface(self, healthInterface):
        from ab.org.allbinary.game.health.Health import Health
        self.healthInterface = healthInterface
    

    def getRTSFormInput(self):
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        return self.rtsFormInput
    

    # throws Exception
    def isDestroyed(self):
        return self.destroyed
    

    # throws Exception
    @java_hints(destroyed="bool")
    def setDestroyed(self, destroyed):
        from ab.org.allbinary.game.combat.destroy.DestroyedLayerProcessor import DestroyedLayerProcessor
        from ab.org.allbinary.view.event.ViewPositionEventHandler import ViewPositionEventHandler
        self.destroyed = destroyed
        if java_predicate(self, "isDestroyed"):
            DestroyedLayerProcessor.getInstance().add(self)
            ViewPositionEventHandler.getInstance().removeListener(self)
    

    def getEndGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.geographicMapCellPositionAreaBase.getOccupyingGeographicMapCellPositionList()
    

    def getGeographicMapCellPositionArea(self):
        return self.geographicMapCellPositionAreaBase
    

    def shouldHandleStartSameAsEnd(self):
        return True
    

    # throws Exception
    @java_hints(ownerLayer="PathFindingLayerInterface")
    def handleCost(self, ownerLayer):
        pass
    

    def getWaypointBehavior(self):
        raise RuntimeError()
    

    def getParentLayer(self):
        raise RuntimeError()
    

    def getRTSLayer2LogHelper(self):
        return self.rtsLayer2LogHelper
    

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
        return False
    

    def getCaptionAnimationHelper(self):
        from ab.org.allbinary.animation.caption.CaptionAnimationHelperBase import CaptionAnimationHelperBase
        raise RuntimeError()
    

    def isShowMoreCaptionStates(self):
        return self.showMoreCaptionStates
    

    # throws Exception
    @java_hints(geographicMapCellHistory="GeographicMapCellHistory", geographicMapCellPositionBasicArrayList="BasicArrayList")
    def init(self, geographicMapCellHistory, geographicMapCellPositionBasicArrayList):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    # throws Exception
    def getCurrentGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    # throws Exception
    def getTopLeftGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getMoveOutOfBuildAreaPath(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    @java_hints(pathsList="BasicArrayList")
    def setClosestGeographicMapCellHistory(self, pathsList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def teleportTo(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
    

    # throws Exception
    @java_hints(resource="int")
    def setLoad(self, resource):
        pass
    

    # throws Exception
    def getSurroundingGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    @java_hints(reason="str")
    def trackTo(self, reason):
        pass
    

    # throws Exception
    @java_hints(dx="int", dy="int")
    def trackToDXY(self, dx, dy):
        pass
    

    def isWaypointListEmptyOrOnlyTargets(self):
        return False
    

    def getTrackingEvent(self):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        raise RuntimeError()
    

    # throws Exception
    @java_hints(allbinaryLayer="AllBinaryLayer", cellPosition="GeographicMapCellPosition")
    def buildingChase(self, allbinaryLayer, cellPosition):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return False
    

    def allStop(self):
        pass
    

    @staticmethod
    def getMinStaticType():
        return 1
    

    @staticmethod
    def getMaxStaticType():
        return 4
    

    @staticmethod
    @java_hints(layerInterface="AllBinaryLayer")
    def isRTSLayer(layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        if layerInterface.getType() >= RTSLayer.getMinStaticType() and layerInterface.getType() <= RTSLayer.getMaxStaticType():
            return True
        return False
    

    def implmentsTickableInterface(self):
        return True
    

    def implmentsGameInputInterface(self):
        return True
    

    def getRootName(self):
        return self.rootName
    

    def getRotationAnimationInterface(self):
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        return self.indexedButShouldBeRotationAnimationInterface
    

    @java_hints(index="int")
    def setFrame(self, index):
        self.getRotationAnimationInterface().setFrame(index)
    

    @java_hints(rotationAnimationInterface="RotationAnimation")
    def setRotationAnimationInterface(self, rotationAnimationInterface):
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        self.indexedButShouldBeRotationAnimationInterface = rotationAnimationInterface
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.input.form.RTSFormInput import RTSFormInput
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
# from org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
# from org.allbinary.animation.RotationAnimation import RotationAnimation
# from org.allbinary.animation.caption.CaptionAnimationHelperBase import CaptionAnimationHelperBase
# from org.allbinary.game.combat.destroy.DestroyedLayerProcessor import DestroyedLayerProcessor
# from org.allbinary.game.health.Health import Health
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.identification.GroupFactory import GroupFactory
# from org.allbinary.game.input.GameInputProcessor import GameInputProcessor
# from org.allbinary.game.input.GameInputProcessorUtil import GameInputProcessorUtil
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
# from org.allbinary.game.layer.waypoint.Waypoint2LogHelper import Waypoint2LogHelper
# from org.allbinary.game.layer.waypoint.WaypointLogHelper import WaypointLogHelper
# from org.allbinary.game.layer.waypoint.WaypointRunnableLogHelper import WaypointRunnableLogHelper
# from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
# from org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.view.event.ViewPositionEventHandler import ViewPositionEventHandler
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.math.LayerDistanceUtil import LayerDistanceUtil
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.view.ViewPositionBase import ViewPositionBase
from ab.org.allbinary.game.layer.RTSLayer2LogHelper import RTSLayer2LogHelper
from ab.org.allbinary.game.layer.RTSLayerUtil import RTSLayerUtil


