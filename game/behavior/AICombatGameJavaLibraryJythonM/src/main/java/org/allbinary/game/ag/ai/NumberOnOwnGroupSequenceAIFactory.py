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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class NumberOnOwnGroupSequenceAIFactory(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        NumberOnOwnGroupSequenceAIFactory._init_fields(self)
    

    # throws Exception
    @java_hints(hashtable="ABHashtable[object, object]", artificialIntelligenceInterface="list[ArtificialIntelligenceInterface]", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def getInstance(self, hashtable, artificialIntelligenceInterface, ownerLayerInterface, gameInput):
        from ab.org.allbinary.game.ag.ai.NumberInSameGroupSequence import NumberInSameGroupSequence
        from ab.org.allbinary.game.ag.ai.NumberOnOwnGroupSequenceAI import NumberOnOwnGroupSequenceAI
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        integerArray = NumberInSameGroupSequence.getInstance().NUMBER_ON_SAME_TEAM_SEQUENCE
        list_ = BasicArrayListD()
        for index in range(0, len(integerArray)):
            integerCanBeNull = hashtable.get(integerArray[index])
            if integerCanBeNull is None:
                break
            list_.add(integerCanBeNull)
        stringBuffer = StringMaker()
        stringBuffer.append("Total AI Properties: ")
        stringBuffer.appendint(list_.size())
        stringBuffer.append(" == Total AI: ")
        stringBuffer.appendint(len(artificialIntelligenceInterface))
        stringBuffer.append(" + 1")
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF(unicode(stringBuffer), self, commonStrings.GET_INSTANCE)
        if (_jw if [_jw for _jw in (len(artificialIntelligenceInterface) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) > list_.size():
            raise Exception("Not enough AI properties.")
        if (_jw if [_jw for _jw in (len(artificialIntelligenceInterface) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < list_.size():
            raise Exception("Too Many AI properties.")
        numberOnSameTeam = [None] * (list_.size())
        for index in range(0, len(numberOnSameTeam)):
            numberOnSameTeam[index] = list_.objectArray[index]
        return NumberOnOwnGroupSequenceAI(numberOnSameTeam, artificialIntelligenceInterface, ownerLayerInterface, gameInput)
# from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


