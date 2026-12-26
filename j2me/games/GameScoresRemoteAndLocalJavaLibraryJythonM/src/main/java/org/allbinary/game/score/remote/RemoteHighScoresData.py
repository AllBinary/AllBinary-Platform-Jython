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
# package org.allbinary.game.score.remote

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RemoteHighScoresData(object):
    SINGLETON = None

    def _init_fields(self):
        self.HIGH_SCORES = "HIGH_SCORES"
        self.CUSTOMER_USER_NAME = "CUSTOMER_USER_NAME"
        self.DISPLAY_NAME = "DISPLAY_NAME"
        self.SCORE = "SCORE"
        self.GAME_INFO = "GAME_INFO"
        self.GAME_CONFIGURATION = "GAME_CONFIGURATION"

    def __init__(self):
        RemoteHighScoresData._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RemoteHighScoresData.SINGLETON


def _RemoteHighScoresData_SINGLETON():
    return RemoteHighScoresData()

lazy_static(RemoteHighScoresData, "SINGLETON", _RemoteHighScoresData_SINGLETON)

