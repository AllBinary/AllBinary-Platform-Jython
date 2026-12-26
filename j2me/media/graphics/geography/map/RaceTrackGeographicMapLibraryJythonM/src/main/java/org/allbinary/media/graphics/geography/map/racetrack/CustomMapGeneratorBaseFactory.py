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
# package org.allbinary.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CustomMapGeneratorBaseFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return CustomMapGeneratorBaseFactory.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    @java_hints(raceTrackGeographicMap="RaceTrackGeographicMap")
    def create(self, raceTrackGeographicMap):
        from ab.org.allbinary.media.graphics.geography.map.racetrack.CustomMapGeneratorBase import CustomMapGeneratorBase
        return CustomMapGeneratorBase()


def _CustomMapGeneratorBaseFactory_instance():
    return CustomMapGeneratorBaseFactory()

lazy_static(CustomMapGeneratorBaseFactory, "instance", _CustomMapGeneratorBaseFactory_instance)

