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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.ag.ai.ArrayAI import ArrayAI


@java_inherited_overloads
class SequenceAI(ArrayAI):
    SEQUENCE_AI = "Sequence AI"
    def _java_defaults(self):
        vars(self).setdefault("index", 0)

    def _init_fields(self):
        if "index" not in vars(self): self.index = 0
    

    @java_hints(artificialIntelligenceInterfaceArray="list[ArtificialIntelligenceInterface]", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, artificialIntelligenceInterfaceArray, ownerLayerInterface, gameInput):
        SequenceAI._java_defaults(self)
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(SequenceAI, self).__init__(artificialIntelligenceInterfaceArray, ownerLayerInterface, gameInput)
        SequenceAI._init_fields(self)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.getArtificialIntelligenceInterface()[self.index].processAI(allBinaryLayerManager)
    

    def next(self):
        from ab.org.allbinary.ai.ArtificialIntelligence import ArtificialIntelligence
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        from ab.org.allbinary.ai.ArtificialIntelligenceTransitionInterface import ArtificialIntelligenceTransitionInterface
        self.index = self.index + 1 if self.index != 2147483647 else -2147483648
        artificialIntelligenceInterface = self.getSelectedArtificialIntelligenceInterface()
        if artificialIntelligenceInterface.getId() == ArtificialIntelligence.AI_ID:
            artificialIntelligenceTransitionInterface = artificialIntelligenceInterface
            artificialIntelligenceTransitionInterface.transition()
    

    def getIndex(self):
        return self.index
    

    @java_hints(index="int")
    def setIndex(self, index):
        self.index = index
    

    def getSelectedArtificialIntelligenceInterface(self):
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        return self.getArtificialIntelligenceInterface()[self.index]
    

    def getName(self):
        return SequenceAI.SEQUENCE_AI
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringBuffer.append(java_super_call(super(SequenceAI, self), "toString"))
        stringBuffer.append(" Selected AI: ")
        stringBuffer.append(StringUtil.getInstance().toString(self.getSelectedArtificialIntelligenceInterface()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.ai.ArtificialIntelligence import ArtificialIntelligence
# from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
# from org.allbinary.ai.ArtificialIntelligenceTransitionInterface import ArtificialIntelligenceTransitionInterface
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


