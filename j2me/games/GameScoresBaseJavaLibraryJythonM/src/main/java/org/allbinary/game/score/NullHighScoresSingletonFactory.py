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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class NullHighScoresSingletonFactory(object):
    SINGLETON = None
    

    @staticmethod
    def getInstance():
        return NullHighScoresSingletonFactory.SINGLETON
# from org.allbinary.string.CommonStrings import CommonStrings


def _NullHighScoresSingletonFactory_SINGLETON():
    from ab.org.allbinary.game.score.HighScores import HighScores
    from ab.org.allbinary.string.CommonStrings import CommonStrings
    return HighScores(CommonStrings.getInstance().LOADING, "High Scores Not Loaded", CommonStrings.getInstance().PERIODS)

lazy_static(NullHighScoresSingletonFactory, "SINGLETON", _NullHighScoresSingletonFactory_SINGLETON)

