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
# package org.allbinary.game.input.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput


@java_inherited_overloads
class BuildingRTSFormInput(RTSFormInput):
    def _java_defaults(self):
        vars(self).setdefault("isUnitProducer", False)
        vars(self).setdefault("buildOnPathGameNotificationEvent", None)
        vars(self).setdefault("spotTakenGameNotificationEvent", None)
        vars(self).setdefault("selectBuildSpotGameNotificationEvent", None)
        vars(self).setdefault("roadCollisionGameNotificationEvent", None)
        vars(self).setdefault("noMoneyGameNotificationEvent", None)
        vars(self).setdefault("buildingCollisionGameNotificationEvent", None)
        vars(self).setdefault("structureToCloseCollisionGameNotificationEvent", None)
        vars(self).setdefault("buildingGameNotificationEvent", None)
        vars(self).setdefault("mapEdgeGameNotificationEvent", None)
        vars(self).setdefault("dropCellPositionHistory", None)

    def _init_fields(self):
        from ab.org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
        if "isUnitProducer" not in vars(self): self.isUnitProducer = False
        if "buildOnPathGameNotificationEvent" not in vars(self): self.buildOnPathGameNotificationEvent = None
        if "spotTakenGameNotificationEvent" not in vars(self): self.spotTakenGameNotificationEvent = None
        if "selectBuildSpotGameNotificationEvent" not in vars(self): self.selectBuildSpotGameNotificationEvent = None
        if "roadCollisionGameNotificationEvent" not in vars(self): self.roadCollisionGameNotificationEvent = None
        if "noMoneyGameNotificationEvent" not in vars(self): self.noMoneyGameNotificationEvent = None
        if "buildingCollisionGameNotificationEvent" not in vars(self): self.buildingCollisionGameNotificationEvent = None
        if "structureToCloseCollisionGameNotificationEvent" not in vars(self): self.structureToCloseCollisionGameNotificationEvent = None
        if "buildingGameNotificationEvent" not in vars(self): self.buildingGameNotificationEvent = None
        if "mapEdgeGameNotificationEvent" not in vars(self): self.mapEdgeGameNotificationEvent = None
        self.dropCellPositionHistory = DropCellPositionHistory.getInstance()
    

    @java_hints(groupInterface="list[Group]", isUnitProducer="bool")
    def __init__(self, groupInterface, isUnitProducer):
        BuildingRTSFormInput._java_defaults(self)
        from ab.org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        super(BuildingRTSFormInput, self).__init__(groupInterface)
        BuildingRTSFormInput._init_fields(self)
        self.isUnitProducer = isUnitProducer
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        basicColorFactory = BasicColorFactory.getInstance()
        self.buildOnPathGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().BUILD_ON_PATH, smallIntegerSingletonFactory.getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
        self.spotTakenGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().SPOT_TAKEN, smallIntegerSingletonFactory.getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
        self.selectBuildSpotGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().SELECT_BUILD_SPOT, smallIntegerSingletonFactory.getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
        self.roadCollisionGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().ROAD_COLLISION, smallIntegerSingletonFactory.getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
        self.noMoneyGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().NO_MONEY, smallIntegerSingletonFactory.getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
        self.buildingCollisionGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().BUILDING_COLLISION, smallIntegerSingletonFactory.getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
        self.structureToCloseCollisionGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().STRUCTURE_TO_CLOSE, smallIntegerSingletonFactory.getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
        self.buildingGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().BUILDING, smallIntegerSingletonFactory.getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
        self.mapEdgeGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().MAP_EDGE, smallIntegerSingletonFactory.getAt(2), basicColorFactory.PINK, BooleanFactory.getInstance().FALSE)
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        java_super_call(super(BuildingRTSFormInput, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
        geographicMapCompositeInterface = allBinaryGameLayerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        self.buildOnPathGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.spotTakenGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.selectBuildSpotGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.roadCollisionGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.noMoneyGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.buildingCollisionGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.structureToCloseCollisionGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.buildingGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
        self.mapEdgeGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
    

    # throws Exception
    @java_hints(associatedRtsLayer="CollidableDestroyableDamageableLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", item="ABCustomItem", itemIndex="int")
    def processGameSpecific(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, itemIndex):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        java_super_call(super(BuildingRTSFormInput, self), "process", layerManager)
        self.buildFromMotionInput(rtsPlayerLayerInterface, layerManager, item, itemIndex)
    

    def isPositionBlocked(self):
        return self.dropCellPositionHistory.isCellPositionWithDrop(self.getSelectedGeographicCellPosition())
    

    @java_hints(item="ABCustomItem")
    def isDemoLocked(self, item):
        from ab.org.allbinary.game.layer.DemoLockedWithCostLayerInterfaceFactoryInterface import DemoLockedWithCostLayerInterfaceFactoryInterface
        from ab.org.allbinary.game.layer.item.LayerInterfaceFactoryImageItem import LayerInterfaceFactoryImageItem
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil
        factoryItem = item
        layerInterfaceFactoryInterface = factoryItem.getLayerInterfaceFactoryInterface()
        if java_predicate(LockedUtil.getInstance(), "isLocked") and java_predicate(layerInterfaceFactoryInterface, "isDemoLocked"):
            return True
        else:
            return False
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", item="ABCustomItem", itemIndex="int")
    def buildFromMotionInput(self, rtsPlayerLayerInterface, layerManager, item, itemIndex):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.system.security.licensing.LockedFeatureNotificationUtil import LockedFeatureNotificationUtil
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF(commonStrings.START, self, "buildFromMotionInput")
        if layerManager is None:
            raise RuntimeError()
        geographicMapCompositeInterface = layerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        if self.isDemoLocked(item):
            rtsPlayerLayerInterface.add(ErrorSound.getInstance())
            LockedFeatureNotificationUtil.getInstance().fireWithColor(geographicMapInterface.getForegroundBasicColor())
            return
        geographicMapCellPosition = self.getSelectedGeographicCellPosition()
        if geographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            if not (java_predicate(self, "isPositionBlocked")):
                geographicMapCellType = geographicMapInterface.getCellTypeAt(geographicMapCellPosition)
                raceTrackGeographicMapCellTypeFactory = geographicMapInterface.getGeographicMapCellTypeFactory()
                if not (raceTrackGeographicMapCellTypeFactory.isPath(geographicMapCellType)):
                    if self.newUnconstructedRTSLayerInterfaceArray[itemIndex] is CollidableDestroyableDamageableLayer.getNullInstance():
                        self.newUnconstructedRTSLayerInterfaceArray.__setitem__(itemIndex, self.getInstance(layerManager, item, geographicMapCellPosition))
                    else:
                        positionedLayer = self.newUnconstructedRTSLayerInterfaceArray[itemIndex]
                        cellPoint = geographicMapCellPosition.getPoint()
                        positionedLayer.setPosition(cellPoint.getX(), cellPoint.getY(), cellPoint.getZ())
                        positionedLayer.geographicMapCellPositionAreaBase.update(geographicMapInterface)
                    rtsLayer = self.newUnconstructedRTSLayerInterfaceArray[itemIndex]
                    self.attemptBuild(rtsPlayerLayerInterface, layerManager, rtsLayer, itemIndex)
                else:
                    rtsPlayerLayerInterface.add(ErrorSound.getInstance())
                    if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                        GameNotificationEventHandler.getInstance().fireEvent(self.buildOnPathGameNotificationEvent)
            else:
                rtsPlayerLayerInterface.add(ErrorSound.getInstance())
                if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                    GameNotificationEventHandler.getInstance().fireEvent(self.spotTakenGameNotificationEvent)
        else:
            rtsPlayerLayerInterface.add(ErrorSound.getInstance())
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.selectBuildSpotGameNotificationEvent)
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", layerInterface="RTSLayer", itemIndex="int")
    def attemptBuild(self, rtsPlayerLayerInterface, layerManager, layerInterface, itemIndex):
        from ab.org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.capital.Capital import Capital
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory
        self.logUtil.putF(unicode(StringMaker().append("Layer: ").append(StringUtil.getInstance().toString(layerInterface))), self, "attemptBuild")
        geographicMapCellPositionArea = layerInterface.geographicMapCellPositionAreaBase
        occupyList = geographicMapCellPositionArea.getOccupyingGeographicMapCellPositionList()
        if not (self.isBuildAttemptValid(rtsPlayerLayerInterface, layerInterface)):
            return False
        geographicMapCellType = None
        for index in range((_jw if [_jw for _jw in (occupyList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            geographicMapCompositeInterface = layerManager
            geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
            geographicMapCellType = geographicMapInterface.getCellTypeAt(occupyList.get(index))
            raceTrackGeographicMapCellTypeFactory = geographicMapInterface.getGeographicMapCellTypeFactory()
            if raceTrackGeographicMapCellTypeFactory.isPath(geographicMapCellType):
                rtsPlayerLayerInterface.add(ErrorSound.getInstance())
                if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                    GameNotificationEventHandler.getInstance().fireEvent(self.roadCollisionGameNotificationEvent)
                return False
        cost = layerInterface.getCost()
        capital = rtsPlayerLayerInterface.getCapital()
        stringBuffer = StringMaker()
        stringBuffer.append("Trying to Build: ")
        stringBuffer.append(layerInterface.getName())
        stringBuffer.append(" for: $")
        stringBuffer.appendint(cost)
        stringBuffer.append(" with ")
        stringBuffer.appendint(int(capital.getTotalMoney()))
        self.logUtil.putF(unicode(stringBuffer), self, "attemptBuild")
        if cost <= capital.getTotalMoney():
            layerInterface.construct(rtsPlayerLayerInterface)
            self.newUnconstructedRTSLayerInterfaceArray.__setitem__(itemIndex, CollidableDestroyableDamageableLayer.getNullInstance())
            capital.removeMoney(cost)
            self.add(rtsPlayerLayerInterface, layerManager, layerInterface)
            return True
        else:
            rtsPlayerLayerInterface.add(ErrorSound.getInstance())
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.noMoneyGameNotificationEvent)
            return False
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerInterface="RTSLayer")
    def isBuildAttemptValid(self, rtsPlayerLayerInterface, layerInterface):
        from ab.org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        geographicMapCellPositionArea = layerInterface.geographicMapCellPositionAreaBase
        occupyList = geographicMapCellPositionArea.getOccupyingGeographicMapCellPositionList()
        if self.dropCellPositionHistory.anyCellPositionWithDrop(occupyList):
            rtsPlayerLayerInterface.add(ErrorSound.getInstance())
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.buildingCollisionGameNotificationEvent)
            return False
        if self.isUnitProducer and self.dropCellPositionHistory.anyCellPositionWithDrop(geographicMapCellPositionArea.getSurroundingGeographicMapCellPositionList()):
            rtsPlayerLayerInterface.add(ErrorSound.getInstance())
            if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                GameNotificationEventHandler.getInstance().fireEvent(self.structureToCloseCollisionGameNotificationEvent)
            return False
        else:
            if self.isSurroundingCellsOffMap(layerInterface):
                rtsPlayerLayerInterface.add(ErrorSound.getInstance())
                if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                    GameNotificationEventHandler.getInstance().fireEvent(self.mapEdgeGameNotificationEvent)
                return False
        return True
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", layerInterface="RTSLayer")
    def add(self, rtsPlayerLayerInterface, layerManager, layerInterface):
        from ab.org.allbinary.game.input.RTSPlayerGameInput import RTSPlayerGameInput
        from ab.org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.media.audio.BuildingSound import BuildingSound
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        geographicMapCellPositionArea = layerInterface.geographicMapCellPositionAreaBase
        occupyList = geographicMapCellPositionArea.getOccupyingGeographicMapCellPositionList()
        self.dropCellPositionHistory.addAll(occupyList, layerInterface)
        rtsPlayerGameInput = rtsPlayerLayerInterface.getPlayerGameInput()
        rtsPlayerGameInput.setSelectedRTSLayer(layerInterface, self.getSelectedGeographicCellPosition())
        layerManager.append(layerInterface)
        rtsPlayerLayerInterface.add(BuildingSound.getInstance())
        if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
            GameNotificationEventHandler.getInstance().fireEvent(self.buildingGameNotificationEvent)
    

    @java_hints(layerInterface="RTSLayer")
    def isSurroundingCellsOffMap(self, layerInterface):
        from ab.org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        geographicMapCellPositionArea = layerInterface.geographicMapCellPositionAreaBase
        occupyList = geographicMapCellPositionArea.getOccupyingGeographicMapCellPositionList()
        surroundList = geographicMapCellPositionArea.getSurroundingGeographicMapCellPositionList()
        occupySize = occupyList.size()
        surroundSize = surroundList.size()
        stringBuffer = StringMaker()
        stringBuffer.append("occupySize: ")
        stringBuffer.appendint(occupySize)
        stringBuffer.append(" surroundSize: ")
        stringBuffer.appendint(surroundSize)
        stringBuffer.append(" surroundList: ")
        stringBuffer.append(StringUtil.getInstance().toString(surroundList))
        self.logUtil.putF(unicode(stringBuffer), self, "isSurroundingCellsOffMap")
        isSurroundOffMap = False
        if occupySize == 1 and surroundSize != 8:
            isSurroundOffMap = True
        elif occupySize == 4 and surroundSize != 12:
            isSurroundOffMap = True
        if occupySize == 0 or isSurroundOffMap:
            return True
        else:
            return False
# from org.allbinary.game.input.RTSPlayerGameInput import RTSPlayerGameInput
# from org.allbinary.game.layer.DemoLockedWithCostLayerInterfaceFactoryInterface import DemoLockedWithCostLayerInterfaceFactoryInterface
# from org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase
# from org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.layer.capital.Capital import Capital
# from org.allbinary.game.layer.item.LayerInterfaceFactoryImageItem import LayerInterfaceFactoryImageItem
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.media.audio.BuildingSound import BuildingSound
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.system.security.licensing.LockedFeatureNotificationUtil import LockedFeatureNotificationUtil
# from org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
# from org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.audio.ErrorSound import ErrorSound
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory


