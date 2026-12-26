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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.score.HighScoresBase import HighScoresBase


@java_inherited_overloads
class NoHighScoresFactory(HighScoresBase):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("NO_HIGH_SCORES", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.NO_HIGH_SCORES = [None] * (0)
    

    @staticmethod
    def getInstance():
        return NoHighScoresFactory.instance
    

    def __init__(self):
        NoHighScoresFactory._java_defaults(self)
        super(NoHighScoresFactory, self).__init__()
        NoHighScoresFactory._init_fields(self)
    

    @java_hints(gameInfo="GameInfo", highScoresResultsListener="HighScoresResultsListener")
    def fetchHighScores(self, gameInfo, highScoresResultsListener):
        from ab.org.allbinary.game.GameInfo import GameInfo
        self.logUtil.putF("Getting No HighScores", self, "fetchHighScores")
        highScoresResultsListener.setHighScoresArray(self.NO_HIGH_SCORES)
    

    def createHighScoresHelper(self):
        from ab.org.allbinary.game.score.HighScoresHelperBase import HighScoresHelperBase
        return HighScoresHelperBase()
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _NoHighScoresFactory_instance():
    return NoHighScoresFactory()

lazy_static(NoHighScoresFactory, "instance", _NoHighScoresFactory_instance)

