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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.input.RTSPlayerGameInputProcessor import RTSPlayerGameInputProcessor


@java_inherited_overloads
class RTSPlayerFireGameInputProcessor(RTSPlayerGameInputProcessor):
    

    def __init__(self, rtsPlayerGameInput):
        super(RTSPlayerFireGameInputProcessor, self).__init__(rtsPlayerGameInput)
    

    # throws Exception
    def processEvent(self, allbinaryLayerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.rtsPlayerGameInput.addForRemoval(gameKeyEvent)
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


