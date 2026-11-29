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
# package org.allbinary.game.ag.ai.sequence

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.ag.ai.sequence.SequenceAI import SequenceAI


@java_inherited_overloads
class NumberLayersSequenceAI(SequenceAI):
    def _java_defaults(self):
        vars(self).setdefault("numberOfLayersLeft", 0)

    def _init_fields(self):
        if "numberOfLayersLeft" not in vars(self): self.numberOfLayersLeft = 0
    

    def __init__(self, numberOfEnemiesLeft, artificialIntelligenceInterface, ownerLayerInterface, gameInput):
        NumberLayersSequenceAI._java_defaults(self)
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(NumberLayersSequenceAI, self).__init__(artificialIntelligenceInterface, ownerLayerInterface, gameInput)
        NumberLayersSequenceAI._init_fields(self)
        self.numberOfLayersLeft = numberOfEnemiesLeft
    

    # throws Exception
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if self.getIndex() == 0:
            if allBinaryLayerManager.getSize() < self.numberOfLayersLeft:
                self.setIndex(1)
        java_super_call(super(NumberLayersSequenceAI, self), "processAI", allBinaryLayerManager)
# from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


