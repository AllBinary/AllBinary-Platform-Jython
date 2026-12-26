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
# package org.allbinary.game.resource

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ResourceLoadingLevelFactory(object):
    instance = None

    def _init_fields(self):
        self.LOAD_EARLY = ResourceLoadingLevel("Load Early", 2147483647)
        self.LOAD_TOUCH = ResourceLoadingLevel("Load Touch", ((((2147483647 - 1) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.LOAD_GAME = ResourceLoadingLevel("Load Game", ((((2147483647 - 2) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.LEVEL = ResourceLoadingLevel("Level", ((((2147483647 - 99) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.MAX_LEVEL = ResourceLoadingLevel("Max Level", ((((2147483647 - 100) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.LOAD_ALL = ResourceLoadingLevel("Load All", -1)
        self.RESOURCE_LOADING_LEVEL_ARRAY = [self.LOAD_ALL, self.MAX_LEVEL, self.LEVEL, self.LOAD_GAME, self.LOAD_TOUCH, self.LOAD_EARLY]

    def __init__(self):
        ResourceLoadingLevelFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ResourceLoadingLevelFactory.instance
    

    @java_hints(level="int")
    def getLevelString(self, level):
        for index in range(0, len(self.RESOURCE_LOADING_LEVEL_ARRAY)):
            if level == self.RESOURCE_LOADING_LEVEL_ARRAY[index].getLevel():
                return self.RESOURCE_LOADING_LEVEL_ARRAY[index].getName()
        return java_str(level)
from ab.org.allbinary.game.resource.ResourceLoadingLevel import ResourceLoadingLevel


def _ResourceLoadingLevelFactory_instance():
    return ResourceLoadingLevelFactory()

lazy_static(ResourceLoadingLevelFactory, "instance", _ResourceLoadingLevelFactory_instance)

