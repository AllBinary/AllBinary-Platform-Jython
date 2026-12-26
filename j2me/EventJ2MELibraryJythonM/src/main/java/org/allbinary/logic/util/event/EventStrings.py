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
# package org.allbinary.logic.util.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class EventStrings(object):
    instance = None

    def _init_fields(self):
        self.PERFORMANCE_MESSAGE = "Use Custom onEvent Methods for needed optimization"
        self.TOTAL_LISTENERS = "Total Listeners: "
        self.LISTENER_LABEL = " Listener: "
        self.FIRE_EVENT = "fireEvent"

    def __init__(self):
        EventStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return EventStrings.instance


def _EventStrings_instance():
    return EventStrings()

lazy_static(EventStrings, "instance", _EventStrings_instance)

