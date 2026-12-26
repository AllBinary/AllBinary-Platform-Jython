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
# package org.allbinary.game.configuration.persistance

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameDifficultyFactory(object):
    instance = None

    def _init_fields(self):
        self.level = 0

    def __init__(self):
        GameDifficultyFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameDifficultyFactory.instance
    

    @java_hints(level="int")
    def setLevel(self, level):
        self.level = level
    

    def getLevel(self):
        return self.level


def _GameDifficultyFactory_instance():
    return GameDifficultyFactory()

lazy_static(GameDifficultyFactory, "instance", _GameDifficultyFactory_instance)

