# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LastFetchHighScoresFactory(object):
    instance = None

    def _init_fields(self):
        self.highScoresArray = NoHighScoresFactory.getInstance().NO_HIGH_SCORES

    def __init__(self):
        LastFetchHighScoresFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if LastFetchHighScoresFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            LastFetchHighScoresFactory.instance = LastFetchHighScoresFactory()
        return LastFetchHighScoresFactory.instance
# from org.allbinary.logic.NullUtil import NullUtil
from ab.org.allbinary.game.score.NoHighScoresFactory import NoHighScoresFactory


def _LastFetchHighScoresFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(LastFetchHighScoresFactory, "instance", _LastFetchHighScoresFactory_instance)

