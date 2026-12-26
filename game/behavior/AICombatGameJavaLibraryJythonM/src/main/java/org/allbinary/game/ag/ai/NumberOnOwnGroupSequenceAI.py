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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.ag.ai.sequence.SequenceAI import SequenceAI


@java_inherited_overloads
class NumberOnOwnGroupSequenceAI(SequenceAI):
    def _java_defaults(self):
        vars(self).setdefault("numberOnSameTeam", None)

    def _init_fields(self):
        if "numberOnSameTeam" not in vars(self): self.numberOnSameTeam = None
    

    @java_hints(numberOnSameTeam="list[int]", artificialIntelligenceInterface="list[ArtificialIntelligenceInterface]", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, numberOnSameTeam, artificialIntelligenceInterface, ownerLayerInterface, gameInput):
        NumberOnOwnGroupSequenceAI._java_defaults(self)
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(NumberOnOwnGroupSequenceAI, self).__init__(artificialIntelligenceInterface, ownerLayerInterface, gameInput)
        NumberOnOwnGroupSequenceAI._init_fields(self)
        self.numberOnSameTeam = numberOnSameTeam
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.game.layer.identification.GroupLayerManagerListener import GroupLayerManagerListener
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        layerInterface = self.getOwnerLayerInterface()
        index = self.getIndex()
        if len(self.numberOnSameTeam) > index:
            size = GroupLayerManagerListener.getInstance().getGroupSizeFromInterface(layerInterface)
            if int(self.numberOnSameTeam[index]) > size:
                self.next()
        java_super_call(super(NumberOnOwnGroupSequenceAI, self), "processAI", allBinaryLayerManager)
# from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.layer.identification.GroupLayerManagerListener import GroupLayerManagerListener
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


