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
# package org.allbinary.game.ag.ai

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.game.ai.ArtificialIntelligenceInterfaceFactoryInterface import ArtificialIntelligenceInterfaceFactoryInterface


class SpinnerAIFactory(ArtificialIntelligenceInterfaceFactoryInterface):
    

    def getInstance(self, hashtable, ownerLayerInterface, gameInput):
        from ab.org.allbinary.game.ag.ai.SpinnerAI import SpinnerAI
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        direction = [Canvas.LEFT]
        return SpinnerAI(direction, ownerLayerInterface, gameInput)
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.util.ABHashtable import ABHashtable


