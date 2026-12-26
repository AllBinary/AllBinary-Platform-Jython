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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class NumberInSameGroupSequence(object):

    def _init_fields(self):
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_ZERO" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_ZERO = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_ONE" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_ONE = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_TWO" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_TWO = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_THREE" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_THREE = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_FOUR" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_FOUR = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_FIVE" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_FIVE = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_SIX" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_SIX = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_SEVEN" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_SEVEN = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_EIGHT" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_EIGHT = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE_NINE" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE_NINE = None
        if "NUMBER_ON_SAME_TEAM_SEQUENCE" not in vars(self): self.NUMBER_ON_SAME_TEAM_SEQUENCE = None
    

    @staticmethod
    def getInstance():
        return NumberInSameGroupSequence()
    

    def __init__(self):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        NumberInSameGroupSequence._init_fields(self)
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_ZERO = smallIntegerSingletonFactory.getAt(100)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_ONE = smallIntegerSingletonFactory.getAt(101)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_TWO = smallIntegerSingletonFactory.getAt(102)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_THREE = smallIntegerSingletonFactory.getAt(103)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_FOUR = smallIntegerSingletonFactory.getAt(104)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_FIVE = smallIntegerSingletonFactory.getAt(105)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_SIX = smallIntegerSingletonFactory.getAt(106)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_SEVEN = smallIntegerSingletonFactory.getAt(107)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_EIGHT = smallIntegerSingletonFactory.getAt(108)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE_NINE = smallIntegerSingletonFactory.getAt(109)
        self.NUMBER_ON_SAME_TEAM_SEQUENCE = [self.NUMBER_ON_SAME_TEAM_SEQUENCE_ZERO, self.NUMBER_ON_SAME_TEAM_SEQUENCE_ONE, self.NUMBER_ON_SAME_TEAM_SEQUENCE_THREE, self.NUMBER_ON_SAME_TEAM_SEQUENCE_FOUR, self.NUMBER_ON_SAME_TEAM_SEQUENCE_FIVE, self.NUMBER_ON_SAME_TEAM_SEQUENCE_SIX, self.NUMBER_ON_SAME_TEAM_SEQUENCE_SEVEN, self.NUMBER_ON_SAME_TEAM_SEQUENCE_EIGHT, self.NUMBER_ON_SAME_TEAM_SEQUENCE_NINE]
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory


