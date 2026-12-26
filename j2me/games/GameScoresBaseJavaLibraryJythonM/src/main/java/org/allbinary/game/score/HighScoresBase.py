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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface


class HighScoresBase(HighScoresFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
    

    def __init__(self):
        HighScoresBase._init_fields(self)
    

    @java_hints(gameInfo="GameInfo", highScoresResultsListener="HighScoresResultsListener")
    def fetchHighScores(self, gameInfo, highScoresResultsListener):
        from ab.org.allbinary.game.GameInfo import GameInfo
        raise RuntimeError()
    

    @java_hints(gameInfo="GameInfo", highScoresResultsListener="HighScoresResultsListener", preload="bool")
    def fetchHighScoresPreload(self, gameInfo, highScoresResultsListener, preload):
        from ab.org.allbinary.game.GameInfo import GameInfo
        raise RuntimeError()
    

    def createHighScoresHelper(self):
        raise RuntimeError()
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.string.CommonStrings import CommonStrings


