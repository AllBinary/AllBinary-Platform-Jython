# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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
# package org.allbinary.game.ai.path

from __future__ import absolute_import, division, print_function, unicode_literals



class BasicAIProcessor(object):

    def _init_fields(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapDirectionUtil import GeographicMapDirectionUtil
        if "name" not in vars(self): self.name = None
        if "geographicMapCellHistory" not in vars(self): self.geographicMapCellHistory = None
        if "geographicMapCellPositionBasicArrayList" not in vars(self): self.geographicMapCellPositionBasicArrayList = None
        if "geographicMapCellPathHistoryInfo" not in vars(self): self.geographicMapCellPathHistoryInfo = None
        if "basicAI" not in vars(self): self.basicAI = None
        self.geographicMapDirectionUtil = GeographicMapDirectionUtil.getInstance()
    

    def __init__(self, name, geographicMapCellHistory, geographicMapCellPathHistoryInfo, chosenPathList, angleInfo, seed):
        from ab.org.allbinary.game.ai.path.BasicDirectionAIHelper import BasicDirectionAIHelper
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.media.graphics.geography.pathfinding.GeographicMapCellPathHistoryInfo import GeographicMapCellPathHistoryInfo
        BasicAIProcessor._init_fields(self)
        self.name = name
        self.geographicMapCellHistory = geographicMapCellHistory
        self.geographicMapCellPositionBasicArrayList = chosenPathList
        self.geographicMapCellPathHistoryInfo = geographicMapCellPathHistoryInfo
        self.setName(name)
        self.setNewPath(geographicMapCellHistory, chosenPathList)
        self.basicAI = BasicDirectionAIHelper(self.getName(), angleInfo)
    

    def setNewPath(self, geographicMapCellHistory, chosenPathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        self.setGeographicMapCellHistory(geographicMapCellHistory)
        self.geographicMapCellPositionBasicArrayList = chosenPathList
        self.init()
    

    def init(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.pathfinding.GeographicMapCellPathHistoryInfo import GeographicMapCellPathHistoryInfo
        self.geographicMapCellPathHistoryInfo = GeographicMapCellPathHistoryInfo()
        self.geographicMapCellPathHistoryInfo.setPreviousOnPathGeographicMapCellPosition(self.geographicMapCellPositionBasicArrayList.get(self.geographicMapCellPositionBasicArrayList.size() - 1))
        self.geographicMapCellPathHistoryInfo.setNextOnPathGeographicMapCellPosition(self.geographicMapCellPositionBasicArrayList.get(self.geographicMapCellPositionBasicArrayList.size() - 1))
        self.update()
    

    # throws Exception
    def goTowardNextChosenOnPathPosition(self, currentGeographicMapCellPosition):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        keyDirection = -1
        goToGeographicMapCellPosition = self.geographicMapCellPathHistoryInfo.getNextChosenOnPathGeographicMapCellPosition()
        geographicMapDirectionData = self.geographicMapDirectionUtil.getDirectionFromCellPositionToAdjacentCellPosition(currentGeographicMapCellPosition, goToGeographicMapCellPosition)
        if geographicMapDirectionData == DirectionFactory.getInstance().NOT_BORDERED_WITH:
            geographicMapDirectionData = self.geographicMapDirectionUtil.getDirectionFromCellPositionToCellPosition(currentGeographicMapCellPosition, goToGeographicMapCellPosition)
        keyDirection = self.basicAI.getAIKeyPressedFromDirection(geographicMapDirectionData)
        return keyDirection
    

    def update(self):
        self.geographicMapCellPathHistoryInfo.setNextUnvisitedOnPathGeographicMapCellPosition(self.getGeographicMapCellHistory().getFirstUnvisited())
        self.geographicMapCellPathHistoryInfo.setNextChosenOnPathGeographicMapCellPosition(self.geographicMapCellPathHistoryInfo.getNextUnvisitedOnPathGeographicMapCellPosition())
    

    # throws Exception
    def processAI(self, myManager, currentGeographicMapCellPosition):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        keyDirection = -1
        if self.geographicMapCellPositionBasicArrayList.contains(currentGeographicMapCellPosition):
            self.update()
            keyDirection = self.goTowardNextChosenOnPathPosition(currentGeographicMapCellPosition)
            self.geographicMapCellPathHistoryInfo.setPreviousOnPathGeographicMapCellPosition(currentGeographicMapCellPosition)
        else:
            keyDirection = self.goTowardNextChosenOnPathPosition(currentGeographicMapCellPosition)
        return keyDirection
    

    def getName(self):
        return self.name
    

    def setName(self, name):
        self.name = name
    

    def getGeographicMapCellPathHistoryInfo(self):
        from ab.org.allbinary.media.graphics.geography.pathfinding.GeographicMapCellPathHistoryInfo import GeographicMapCellPathHistoryInfo
        return self.geographicMapCellPathHistoryInfo
    

    def setGeographicMapCellPathHistoryInfo(self, geographicMapCellPathHistoryInfo):
        from ab.org.allbinary.media.graphics.geography.pathfinding.GeographicMapCellPathHistoryInfo import GeographicMapCellPathHistoryInfo
        self.geographicMapCellPathHistoryInfo = geographicMapCellPathHistoryInfo
    

    def getGeographicMapCellHistory(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        return self.geographicMapCellHistory
    

    def setGeographicMapCellHistory(self, geographicMapCellHistory):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        self.geographicMapCellHistory = geographicMapCellHistory
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapDirectionUtil import GeographicMapDirectionUtil
# from org.allbinary.media.graphics.geography.pathfinding.GeographicMapCellPathHistoryInfo import GeographicMapCellPathHistoryInfo


