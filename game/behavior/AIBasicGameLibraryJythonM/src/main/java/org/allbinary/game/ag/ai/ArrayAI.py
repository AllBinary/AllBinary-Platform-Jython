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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class ArrayAI(BasicAI):
    def _java_defaults(self):
        vars(self).setdefault("artificialIntelligenceInterfaceArray", None)

    def _init_fields(self):
        if "artificialIntelligenceInterfaceArray" not in vars(self): self.artificialIntelligenceInterfaceArray = None
    

    def __init__(self, artificialIntelligenceInterface, ownerLayerInterface, gameInput):
        ArrayAI._java_defaults(self)
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(ArrayAI, self).__init__(ownerLayerInterface, gameInput)
        ArrayAI._init_fields(self)
        self.artificialIntelligenceInterfaceArray = artificialIntelligenceInterface
    

    # throws Exception
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        size = len(self.artificialIntelligenceInterfaceArray)
        for index in range(0, size):
            self.artificialIntelligenceInterfaceArray[index].processAI(allBinaryLayerManager)
    

    def getArtificialIntelligenceInterface(self):
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        return self.artificialIntelligenceInterfaceArray
# from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


