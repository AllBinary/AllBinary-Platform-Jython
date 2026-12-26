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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.motion.button.TouchButtonResource import TouchButtonResource


@java_inherited_overloads
class TouchButtonGenericActionResource(TouchButtonResource):
    instance = None
    

    @staticmethod
    def getInstance():
        return TouchButtonGenericActionResource.instance
    

    def __init__(self):
        super(TouchButtonGenericActionResource, self).__init__("/touch_button_generic_action_64_by_64.png", "/touch_button_generic_action_hint_64_by_64.png")


def _TouchButtonGenericActionResource_instance():
    return TouchButtonGenericActionResource()

lazy_static(TouchButtonGenericActionResource, "instance", _TouchButtonGenericActionResource_instance)

