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

from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.SteeringVisitor import SteeringVisitor
from ab.org.allbinary.game.layer.unit.UnitWaypointBehavior import UnitWaypointBehavior


@java_inherited_overloads
class UnitWaypointBehavior2(UnitWaypointBehavior):
    runningWaypointPathList = None
    TARGET_DISTANCE = "Target Distance"
    TARGET_LAYER = "Target Layer"
    @java_inherited_overloads
    class BuildingSteeringVisitor(SteeringVisitor):
        def _java_defaults(self):
            vars(self).setdefault("positionList", None)

        def _init_fields(self):
            from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
            self.positionList = BasicArrayListD()

        def __init__(self):
            UnitWaypointBehavior2.BuildingSteeringVisitor._java_defaults(self)
            super(UnitWaypointBehavior2.BuildingSteeringVisitor, self).__init__()
            UnitWaypointBehavior2.BuildingSteeringVisitor._init_fields(self)
        

        def visit(self, anyType):
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
            from ab.org.allbinary.logic.NullUtil import NullUtil
            from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
            from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
            logUtil = LogUtil.getInstance()
            try:
                if self.getList().size() > 0:
                    allbinaryLayer = self.getList().get(0)
                    cellPosition = self.getPositionList().get(0)
                    clear = self._java_outer.buildingChase(allbinaryLayer, cellPosition)
                    if clear:
                        self.getList().clear()
                        self.positionList.clear()
                        return NullUtil.getInstance().NULL_OBJECT
                    return BooleanFactory.getInstance().FALSE
                return NullUtil.getInstance().NULL_OBJECT
            except Exception as e:
                commonStrings = CommonStrings.getInstance()
                logUtil.put(commonStrings.EXCEPTION, self, "visit", e)
                return NullUtil.getInstance().NULL_OBJECT
        

        def getPositionList(self):
            from ab.org.allbinary.util.BasicArrayList import BasicArrayList
            return self.positionList
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("unitWaypointStrings", None)
        vars(self).setdefault("basicColorFactory", None)
        vars(self).setdefault("layerDistanceUtil", None)
        vars(self).setdefault("pathFindingThreadPool", None)
        vars(self).setdefault("progressTimeDelayHelper", None)
        vars(self).setdefault("wanderPathsList", None)
        vars(self).setdefault("waypointPathRunnable", None)
        vars(self).setdefault("sensorRange", 0)
        vars(self).setdefault("closeRange", 0)
        vars(self).setdefault("nextUnvisitedPathGeographicMapCellPosition", None)
        vars(self).setdefault("afterNextUnvisitedPathGeographicMapCellPosition", None)
        vars(self).setdefault("waitingOnTargetPath", False)
        vars(self).setdefault("waitingOnWaypointPath", False)
        vars(self).setdefault("targetWithoutCachedPathLayerInterface", None)
        vars(self).setdefault("buildingSteeringVisitor", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.math.LayerDistanceUtil import LayerDistanceUtil
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.thread.PathFindingThreadPool import PathFindingThreadPool
        self.logUtil = LogUtil.getInstance()
        self.unitWaypointStrings = UnitWaypointStrings.getInstance()
        self.basicColorFactory = BasicColorFactory.getInstance()
        self.layerDistanceUtil = LayerDistanceUtil.getInstance()
        self.pathFindingThreadPool = PathFindingThreadPool.getInstance()
        if "progressTimeDelayHelper" not in vars(self): self.progressTimeDelayHelper = None
        if "wanderPathsList" not in vars(self): self.wanderPathsList = None
        if "waypointPathRunnable" not in vars(self): self.waypointPathRunnable = None
        self.sensorRange = 0
        self.closeRange = 0
        self.nextUnvisitedPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.afterNextUnvisitedPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        if "waitingOnTargetPath" not in vars(self): self.waitingOnTargetPath = False
        if "waitingOnWaypointPath" not in vars(self): self.waitingOnWaypointPath = False
        self.targetWithoutCachedPathLayerInterface = CollidableDestroyableDamageableLayer.getNullInstance()
        self.buildingSteeringVisitor = java_new_inner(self, BuildingSteeringVisitor)
    

    def __init__(self, ownerAdvancedRTSGameLayer, fakeWaypoint):
        UnitWaypointBehavior2._java_defaults(self)
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.MultipassWaypointPathRunnable import MultipassWaypointPathRunnable
        from ab.org.allbinary.game.layer.WaypointPathRunnable import WaypointPathRunnable
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        super(UnitWaypointBehavior2, self).__init__(ownerAdvancedRTSGameLayer, fakeWaypoint)
        UnitWaypointBehavior2._init_fields(self)
        self.progressTimeDelayHelper = TimeDelayHelper(5000)
        self.wanderPathsList = BasicArrayListD()
        features = Features.getInstance()
        self.waypointPathRunnable = (MultipassWaypointPathRunnable() if java_predicate(J2MEUtil, "isHTML") else WaypointPathRunnable())
    

    def initRange(self, weaponRange):
        java_super_call(super(UnitWaypointBehavior2, self), "initRange", weaponRange)
        self.closeRange = weaponRange
        self.sensorRange = weaponRange * 4
        self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.initRange(self.associatedAdvancedRTSGameLayer, self.closeRange, self.sensorRange)
    

    def getNextUnvisitedPathGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.nextUnvisitedPathGeographicMapCellPosition
    

    def isRunning(self):
        if java_predicate(self.waypointPathRunnable, "isRunning"):
            return True
        else:
            return False
    

    # throws Exception
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if java_predicate(self.waypointPathRunnable, "isRunning"):
            if self.waypointPathsListP != UnitWaypointBehavior2.runningWaypointPathList:
                self.waypointPathRunnable.setRunning(False)
                if self.waitingOnTargetPath:
                    self.setTargetPath()
                elif self.waitingOnWaypointPath:
                    self.setWaypointPath(self.waypointPathRunnable.getTargetLayer())
                else:
                    raise Exception("Should not happen")
            else:
                return
        self.processTargetList()
        if not (java_predicate(self.waypointPathRunnable, "isRunning")):
            self.processWaypoint()
        else:
            return
        if not (java_predicate(self.waypointPathRunnable, "isRunning")):
            self.processTargeting()
        else:
            return
        if not (java_predicate(self.waypointPathRunnable, "isRunning")):
            self.teleportIfNoProgress()
        else:
            return
    

    # throws Exception
    def onEnemyMovement(self, layerInterface):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        anotherTargetDistance = self.layerDistanceUtil.getDistance(self.associatedAdvancedRTSGameLayer, layerInterface)
        if layerInterface == self.currentTargetLayerInterfaceP:
            self.setCurrentTargetDistance(anotherTargetDistance)
        else:
            self.processPossibleTarget(layerInterface, anotherTargetDistance)
    

    # throws Exception
    def processPossibleTarget(self, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        isShorterThanCurrentTargetDistance = self.getCurrentTargetDistance() > anotherTargetDistance
        isCurrentTargetDestroyed = self.currentTargetLayerInterfaceP != CollidableDestroyableDamageableLayer.getNullInstance() and java_predicate(self.currentTargetLayerInterfaceP, "isDestroyed")
        self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.processPossibleTarget(self.associatedAdvancedRTSGameLayer, self, layerInterface, anotherTargetDistance, isShorterThanCurrentTargetDistance, isCurrentTargetDestroyed)
        if java_predicate(self, "isWaypointListEmptyOrOnlyTargets") and self.isInSensorRange(layerInterface, anotherTargetDistance) and (isShorterThanCurrentTargetDistance or isCurrentTargetDestroyed):
            self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.processSetTarget(self.associatedAdvancedRTSGameLayer, self, layerInterface, anotherTargetDistance)
            self.setTarget(layerInterface, anotherTargetDistance)
        elif self.isCloseRange(layerInterface, anotherTargetDistance) and (isShorterThanCurrentTargetDistance or isCurrentTargetDestroyed):
            self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.processPossibleTargetCloser(self.associatedAdvancedRTSGameLayer, self, layerInterface, anotherTargetDistance)
            self.setTarget(layerInterface, anotherTargetDistance)
    

    # throws Exception
    def teleportIfNoProgress(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        if java_predicate(self, "isTrackingWaypoint") or java_predicate(self.associatedAdvancedRTSGameLayer.getParentLayer(), "isDestroyed"):
            if java_predicate(self.progressTimeDelayHelper, "isTimeTNT") and self.nextUnvisitedPathGeographicMapCellPosition != SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
                self.associatedAdvancedRTSGameLayer.teleportTo(self.nextUnvisitedPathGeographicMapCellPosition)
            if java_predicate(self.getCompleteTimeDelayHelper(), "isTimeTNT"):
                geographicMapCellPosition = self.currentGeographicMapCellHistoryP.getTracked().get(self.currentGeographicMapCellHistoryP.getSize() - 1)
                self.associatedAdvancedRTSGameLayer.teleportTo(geographicMapCellPosition)
    

    # throws Exception
    def setTarget(self, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.setTarget(self.associatedAdvancedRTSGameLayer, self, layerInterface, anotherTargetDistance)
        self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.TARGET, BasicColorFactory.getInstance().GREEN)
        self.associatedAdvancedRTSGameLayer.setLoad(0)
        self.setCurrentTargetDistance(anotherTargetDistance)
        self.setCurrentTargetLayerInterface(layerInterface)
        self.setTrackingWaypoint(False)
        self.targetList.clear()
        if not (self.isCloseRange(layerInterface, anotherTargetDistance)) and self.canInsertWaypoint(0, self.currentTargetLayerInterfaceP):
            geographicMapCellPosition = self.associatedAdvancedRTSGameLayer.getCurrentGeographicMapCellPosition()
            pathFindingLayerInterface = (self.currentTargetLayerInterfaceP)
            waypoint = pathFindingLayerInterface.getWaypointBehavior().getWaypoint()
            list_ = waypoint.getPathsListFromCacheOnly(geographicMapCellPosition)
            self.setWaypointPathsList(list_)
            if self.waypointPathsListP is None:
                self.targetWithoutCachedPathLayerInterface = self.currentTargetLayerInterfaceP
            elif self.waypointPathsListP.size() != 0:
                self.setTargetPath()
    

    # throws Exception
    def setTargetPath(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        if self.currentTargetLayerInterfaceP != CollidableDestroyableDamageableLayer.getNullInstance():
            if java_predicate(self.currentTargetLayerInterfaceP, "isDestroyed"):
                self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.setTargetPath(self.associatedAdvancedRTSGameLayer)
                self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.KILL, self.basicColorFactory.ORANGE)
                self.clearTarget()
                return
            if self.currentTargetLayerInterfaceP == self.waypointPathRunnable.getTargetLayer():
                self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.setTargetPathIgnoreNewPath(self.associatedAdvancedRTSGameLayer, self)
                self.insertWaypoint(0, self.currentTargetLayerInterfaceP)
                self.setRandomGeographicMapCellHistory(self.waypointPathsListP)
    

    # throws Exception
    def setGeographicMapCellHistoryPath(self, geographicMapCellPositionBasicArrayList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        self.setCurrentPathGeographicMapCellPosition(SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION)
        self.nextUnvisitedPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        java_super_call(super(UnitWaypointBehavior2, self), "setGeographicMapCellHistoryPath", geographicMapCellPositionBasicArrayList)
    

    # throws Exception
    def processWaypoint(self):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        size = self.targetList.size()
        if size > 0:
            targetLayer = self.targetList.get(0)
            self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.processWaypoint(self.associatedAdvancedRTSGameLayer, self, targetLayer, size)
            if java_predicate(targetLayer, "isDestroyed"):
                self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.WAYPOINT_DESTROYED_SHORT, self.basicColorFactory.YELLOW)
                self.removeWaypoint(targetLayer, self.unitWaypointStrings.WAYPOINT_DESTROYED)
            else:
                geographicMapCellPosition = self.associatedAdvancedRTSGameLayer.getCurrentGeographicMapCellPosition()
                if java_predicate(self, "isTrackingWaypoint"):
                    self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.processWaypointTracked(self.associatedAdvancedRTSGameLayer, self)
                    if self.visitIfAtMidPoint(geographicMapCellPosition):
                        self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.processWaypointTrackedVisit(self.associatedAdvancedRTSGameLayer, geographicMapCellPosition)
                    if java_predicate(self.currentGeographicMapCellHistoryP, "isAllVisited2") and self.currentTargetLayerInterfaceP != CollidableDestroyableDamageableLayer.getNullInstance():
                        oldWaypointLayer = self.currentTargetLayerInterfaceP
                        oldWaypointLayer.getWaypointBehavior().getWaypoint().visit(self.associatedAdvancedRTSGameLayer)
                        self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.ALL_VISITED_SHORT, self.basicColorFactory.GREEN)
                        self.removeWaypoint(self.currentTargetLayerInterfaceP, self.unitWaypointStrings.ALL_VISITED)
                elif self.currentTargetLayerInterfaceP is None or self.waypointOverridesAttacking:
                    list_ = targetLayer.getWaypointBehavior().getWaypoint().getPathsListFromCacheOnly(geographicMapCellPosition)
                    self.setWaypointPathsList(list_)
                    if self.waypointPathsListP is None:
                        self.waitingOnWaypointPath = True
                        self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.THINKING, self.basicColorFactory.GREEN)
                        self.runWaypointPathTask(targetLayer)
                        return
                    self.setWaypointPath(targetLayer)
    

    # throws Exception
    def wander(self):
        if java_predicate(self.currentGeographicMapCellHistoryP, "isAllVisited2"):
            self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.wander(self.associatedAdvancedRTSGameLayer)
            self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.WANDERING, self.basicColorFactory.RED)
            self.wanderPathsList.clear()
            self.wanderPathsList.add(self.associatedAdvancedRTSGameLayer.getSurroundingGeographicMapCellPositionList())
            self.setRandomGeographicMapCellHistory(self.wanderPathsList)
        self.visitIfAtMidPoint(self.getCurrentPathGeographicMapCellPosition())
        self.updateCurrentPathGeographicMapCellPosition()
        self.associatedAdvancedRTSGameLayer.trackTo(self.unitWaypointStrings.NEXT_PATH_NODE)
    

    def visitIfAtMidPoint(self, geographicMapCellPosition):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        unitLayer = self.associatedAdvancedRTSGameLayer
        if geographicMapCellPosition != SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION and self.nextUnvisitedPathGeographicMapCellPosition == geographicMapCellPosition:
            point = geographicMapCellPosition.getMidPoint()
            afterNextPoint = self.afterNextUnvisitedPathGeographicMapCellPosition.getMidPoint()
            beyondMidPoint = True
            if geographicMapCellPosition.getColumn() == self.afterNextUnvisitedPathGeographicMapCellPosition.getColumn():
                pass
            elif point.getX() < afterNextPoint.getX():
                if unitLayer.getXP() + unitLayer.getHalfWidth() < point.getX():
                    beyondMidPoint = False
            else:
                if unitLayer.getXP() + unitLayer.getHalfWidth() > point.getX():
                    beyondMidPoint = False
            if geographicMapCellPosition.getRow() == self.afterNextUnvisitedPathGeographicMapCellPosition.getRow():
                pass
            elif point.getY() < afterNextPoint.getY():
                if unitLayer.getYP() + unitLayer.getHalfHeight() < point.getY():
                    beyondMidPoint = False
            else:
                if unitLayer.getYP() + unitLayer.getHalfHeight() > point.getY():
                    beyondMidPoint = False
            if beyondMidPoint:
                return self.currentGeographicMapCellHistoryP.visit(geographicMapCellPosition)
        return False
    

    # throws Exception
    def processTargetList(self):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.targetWithoutCachedPathLayerInterface = CollidableDestroyableDamageableLayer.getNullInstance()
        for index in range(self.getPossibleTargetList().size() - 1, 0 - 1, -1):
            layerInterface = self.getPossibleTargetList().get(index)
            if java_predicate(layerInterface, "isDestroyed"):
                self.getPossibleTargetList().remove(layerInterface)
            else:
                self.onEnemyMovement(layerInterface)
        if self.targetWithoutCachedPathLayerInterface != CollidableDestroyableDamageableLayer.getNullInstance():
            self.waitingOnTargetPath = True
            self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.THINKING_ABOUT_TARGET, self.basicColorFactory.GREEN)
            self.runWaypointPathTask(self.currentTargetLayerInterfaceP)
        self.getPossibleTargetList().clear()
    

    # throws Exception
    def processTargeting(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        if self.currentTargetLayerInterfaceP != CollidableDestroyableDamageableLayer.getNullInstance() and (self.isInSensorRange(self.currentTargetLayerInterfaceP, self.getCurrentTargetDistance()) or java_predicate(self, "isTrackingWaypoint")):
            if java_predicate(self.currentTargetLayerInterfaceP, "isDestroyed"):
                self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.targetDestroyed(self.associatedAdvancedRTSGameLayer)
                self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.KILL, self.basicColorFactory.ORANGE)
                self.clearTarget()
                return
            dx = 0
            dy = 0
            if java_predicate(self, "isTrackingWaypoint"):
                self.updateCurrentPathGeographicMapCellPosition()
                point = self.nextUnvisitedPathGeographicMapCellPosition.getMidPoint()
                dx = self.associatedAdvancedRTSGameLayer.getXP() + self.associatedAdvancedRTSGameLayer.getHalfWidth() - point.getX()
                dy = self.associatedAdvancedRTSGameLayer.getYP() + self.associatedAdvancedRTSGameLayer.getHalfHeight() - point.getY()
                self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.processTargeting(self.associatedAdvancedRTSGameLayer, dx, dy)
            else:
                self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.processTargetingNonWayPoint(self.associatedAdvancedRTSGameLayer, dx, dy)
                dx = (self.associatedAdvancedRTSGameLayer.getXP() + self.associatedAdvancedRTSGameLayer.getHalfWidth()) - (self.currentTargetLayerInterfaceP.getXP() + self.currentTargetLayerInterfaceP.getHalfWidth())
                dy = (self.associatedAdvancedRTSGameLayer.getYP() + self.associatedAdvancedRTSGameLayer.getHalfHeight()) - (self.currentTargetLayerInterfaceP.getYP() + self.currentTargetLayerInterfaceP.getHalfHeight())
            self.associatedAdvancedRTSGameLayer.trackToDXY(dx, dy)
        else:
            if java_predicate(self.associatedAdvancedRTSGameLayer.getParentLayer(), "isDestroyed"):
                self.wander()
            else:
                if self.associatedAdvancedRTSGameLayer.showMoreCaptionStates:
                    self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.STOP, self.basicColorFactory.YELLOW)
                self.associatedAdvancedRTSGameLayer.allStop()
    

    def updateCurrentPathGeographicMapCellPosition(self):
        self.setLastPathGeographicMapCellPosition(self.getCurrentPathGeographicMapCellPosition())
        self.setCurrentPathGeographicMapCellPosition(self.nextUnvisitedPathGeographicMapCellPosition)
        self.nextUnvisitedPathGeographicMapCellPosition = self.currentGeographicMapCellHistoryP.getFirstUnvisited()
        self.afterNextUnvisitedPathGeographicMapCellPosition = self.currentGeographicMapCellHistoryP.getAfterIfNotLast(self.nextUnvisitedPathGeographicMapCellPosition)
        if self.getCurrentPathGeographicMapCellPosition() != self.nextUnvisitedPathGeographicMapCellPosition:
            self.progressTimeDelayHelper.setStartTimeTNT()
    

    # throws Exception
    def setWaypointPath(self, waypointLayer):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        if self.waypointPathsListP.size() != 0:
            self.setCurrentTargetLayerInterface(waypointLayer)
            MAX = 2147483647
            self.setCurrentTargetDistance(MAX)
            self.setRandomGeographicMapCellHistory(self.waypointPathsListP)
        else:
            waypointLayer.getWaypointBehavior().getWaypoint().visit(self.associatedAdvancedRTSGameLayer)
            self.associatedAdvancedRTSGameLayer.getCaptionAnimationHelper().update(self.unitWaypointStrings.ALREADY_THERE_SHORT, self.basicColorFactory.YELLOW)
            self.removeWaypoint(waypointLayer, self.unitWaypointStrings.ALREADY_THERE)
    

    # throws Exception
    def runWaypointPathTask(self, waypointLayer):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        self.setWaypointPathsList(UnitWaypointBehavior2.runningWaypointPathList)
        if java_predicate(self.waypointPathRunnable, "isRunning"):
            raise Exception("Should never be running here")
        self.waypointPathRunnable.setRunning(True)
        self.waypointPathRunnable.setUnitLayer(self.associatedAdvancedRTSGameLayer)
        self.waypointPathRunnable.setTargetLayer(waypointLayer)
        self.pathFindingThreadPool.runTask(self.waypointPathRunnable)
    

    # throws Exception
    def removeWaypoint(self, waypointLayer, reason):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.removeWaypoint(self.associatedAdvancedRTSGameLayer, self, waypointLayer, reason)
        self.targetList.remove(waypointLayer)
        self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.removeWaypointList(self.associatedAdvancedRTSGameLayer, self, self.targetList)
        if self.currentTargetLayerInterfaceP == waypointLayer:
            self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.removeWaypointClear(self.associatedAdvancedRTSGameLayer)
            self.clearTarget()
    

    # throws Exception
    def clearTarget(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.clearTarget(self.associatedAdvancedRTSGameLayer)
        self.setCurrentTargetLayerInterface(CollidableDestroyableDamageableLayer.getNullInstance())
        self.setTrackingWaypoint(False)
        MAX = 2147483647
        self.setCurrentTargetDistance(MAX)
        TrackingEventHandler.getInstance().fireEvent(self.associatedAdvancedRTSGameLayer.getTrackingEvent())
    

    def isWaypointListEmptyOrOnlyTargets(self):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.targetList
        if list_.size() == 0:
            return True
        for index in range(list_.size() - 1, 0 - 1, -1):
            layerInterface = list_.get(index)
            if java_predicate(layerInterface, "isWaypointListEmptyOrOnlyTargets"):
                return False
        return True
    

    def isCloseRange(self, layerInterface, targetDistance):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        return targetDistance < self.closeRange + layerInterface.getHalfHeight()
    

    def isInSensorRange(self, layerInterface, targetDistance):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        return targetDistance < self.sensorRange + layerInterface.getHalfHeight()
    

    def getCurrentTargetingStateString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        stringBuffer = StringMaker()
        if self.currentTargetLayerInterfaceP != CollidableDestroyableDamageableLayer.getNullInstance():
            stringBuffer.append(UnitWaypointBehavior2.TARGET_LAYER)
            stringBuffer.append(self.commonSeps.SPACE)
            stringBuffer.append(self.currentTargetLayerInterfaceP.getName())
            stringBuffer.append(" with ")
            stringBuffer.append(UnitWaypointBehavior2.TARGET_DISTANCE)
            stringBuffer.append(self.commonSeps.SPACE)
            stringBuffer.appendint(int(self.getCurrentTargetDistance()))
        return unicode(stringBuffer)
    

    # throws Exception
    def addWaypointFromUser(self, advancedRTSGameLayer):
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        if java_predicate(advancedRTSGameLayer, "isDestroyed"):
            raise Exception("Trying to add a dead: " + unicode(advancedRTSGameLayer))
        self.associatedAdvancedRTSGameLayer.waypoint2LogHelperP.addWaypointFromUser(self.associatedAdvancedRTSGameLayer, advancedRTSGameLayer)
        self.targetList.clear()
        self.targetList.add(advancedRTSGameLayer)
        self.clearTarget()
    

    # throws Exception
    def addBuildingChase(self, allbinaryLayer, cellPosition):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        if not (self.buildingSteeringVisitor.getList().contains(allbinaryLayer)):
            self.buildingSteeringVisitor.getList().add(allbinaryLayer)
            self.buildingSteeringVisitor.getPositionList().add(cellPosition)
        if not (self.getSteeringVisitorList().contains(self.buildingSteeringVisitor)):
            self.getSteeringVisitorList().add(self.buildingSteeringVisitor)
    

    # throws Exception
    def buildingChase(self, allbinaryLayer, cellPosition):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.associatedAdvancedRTSGameLayer.buildingChase(allbinaryLayer, cellPosition)
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
# from org.allbinary.game.layer.MultipassWaypointPathRunnable import MultipassWaypointPathRunnable
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.WaypointPathRunnable import WaypointPathRunnable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.WaypointPathRunnableBase import WaypointPathRunnableBase
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
# from org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.math.LayerDistanceUtil import LayerDistanceUtil
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
# from org.allbinary.thread.PathFindingThreadPool import PathFindingThreadPool
# from org.allbinary.thread.ThreadPool import ThreadPool
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
from ab.org.allbinary.game.layer.unit.UnitWaypointStrings import UnitWaypointStrings


def _UnitWaypointBehavior2_runningWaypointPathList():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(UnitWaypointBehavior2, "runningWaypointPathList", _UnitWaypointBehavior2_runningWaypointPathList)

