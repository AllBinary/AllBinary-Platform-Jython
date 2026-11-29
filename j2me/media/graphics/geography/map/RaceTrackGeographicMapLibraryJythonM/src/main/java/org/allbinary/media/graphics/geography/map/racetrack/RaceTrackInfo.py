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
# package org.allbinary.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals



class RaceTrackInfo(object):

    def _init_fields(self):
        if "id" not in vars(self): self.id = None
        if "name" not in vars(self): self.name = None
        if "raceTrackFrictionProperties" not in vars(self): self.raceTrackFrictionProperties = None
        if "foregroundBasicColor" not in vars(self): self.foregroundBasicColor = None
        if "backgroundBasicColor" not in vars(self): self.backgroundBasicColor = None
        if "qualifyTime" not in vars(self): self.qualifyTime = 0
        if "worstContinuePosition" not in vars(self): self.worstContinuePosition = 0
        if "totalLaps" not in vars(self): self.totalLaps = 0
    

    def __init__(self, id, name, raceTrackFrictionProperties, foregroundBasicColor, backgroundBasicColor, qualifyTime, worstContinuePosition, totalLaps):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        RaceTrackInfo._init_fields(self)
        self.id = id
        self.name = name
        self.raceTrackFrictionProperties = raceTrackFrictionProperties
        self.backgroundBasicColor = backgroundBasicColor
        self.foregroundBasicColor = foregroundBasicColor
        self.qualifyTime = qualifyTime
        self.worstContinuePosition = worstContinuePosition
        self.totalLaps = totalLaps
    

    def getId(self):
        return self.id
    

    def setId(self, id):
        self.id = id
    

    def getName(self):
        return self.name
    

    def setName(self, name):
        self.name = name
    

    def getQualifyTime(self):
        return self.qualifyTime
    

    def setQualifyTime(self, qualifyTime):
        self.qualifyTime = qualifyTime
    

    def getWorstContinuePosition(self):
        return self.worstContinuePosition
    

    def setWorstContinuePosition(self, worstContinuePosition):
        self.worstContinuePosition = worstContinuePosition
    

    def getTotalLaps(self):
        return self.totalLaps
    

    def setTotalLaps(self, totalLaps):
        self.totalLaps = totalLaps
    

    def getForegroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.foregroundBasicColor
    

    def setForegroundBasicColor(self, foregroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.foregroundBasicColor = foregroundBasicColor
    

    def getBackgroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.backgroundBasicColor
    

    def setBackgroundBasicColor(self, backgroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.backgroundBasicColor = backgroundBasicColor
    

    def getRaceTrackFrictionProperties(self):
        return self.raceTrackFrictionProperties
    

    def setRaceTrackFrictionProperties(self, raceTrackFrictionProperties):
        self.raceTrackFrictionProperties = raceTrackFrictionProperties
# from org.allbinary.graphics.color.BasicColor import BasicColor


