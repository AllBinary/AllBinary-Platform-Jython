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
# package org.allbinary.game.score

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.score.HighScoresHelperBase import HighScoresHelperBase


@java_inherited_overloads
class HighScoresHelper2(HighScoresHelperBase):
    def _java_defaults(self):
        vars(self).setdefault("circularIndexUtil", None)
        vars(self).setdefault("selectedHighScores", None)

    def _init_fields(self):
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.circularIndexUtil = CircularIndexUtil.createInstanceAt(0, 0)
        self.selectedHighScores = NullHighScoresSingletonFactory.getInstance()

    def __init__(self):
        HighScoresHelper2._java_defaults(self)
        super(HighScoresHelper2, self).__init__()
        HighScoresHelper2._init_fields(self)
    

    @java_hints(selectedHighScores="HighScores")
    def setSelectedHighScores(self, selectedHighScores):
        self.selectedHighScores = selectedHighScores
    

    def getSelectedHighScores(self):
        return self.selectedHighScores
    

    @java_hints(highScoresArrayP="list[HighScores]")
    def setHighScoresArray(self, highScoresArrayP):
        java_super_call(super(HighScoresHelper2, self), "setHighScoresArray", highScoresArrayP)
        self.circularIndexUtil.setSize(len(self.highScoresArrayP))
        self.selectHighScores()
    

    def selectHighScores(self):
        from ab.org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
        if len(self.highScoresArrayP) == 0:
            self.setSelectedHighScores(NullHighScoresSingletonFactory.getInstance())
            return
        self.circularIndexUtil.next()
        highScores = self.highScoresArrayP[self.circularIndexUtil.getIndex()]
        index = 0
        while highScores.getTotal() < 1 and index < len(self.highScoresArrayP):
            highScores = self.highScoresArrayP[self.circularIndexUtil.next()]
            index = index + 1 if index != 2147483647 else -2147483648
        self.setSelectedHighScores(highScores)
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
from ab.org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory


