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
# package org.allbinary.graphics.j2me.workarea.tools

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MouseStrings(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.MOUSE_PRESSED = "mousePressed"
        self.MOUSE_RELEASED = "mouseReleased"
        self.MOUSE_CLICKED = "mouseClicked"
        self.MOUSE_DRAGGED = "mouseDragged"
        self.MOUSE_MOVED = "mouseMoved"
        self.MOUSE_PRESSED_LABEL = "MousePressed" + java_str(CommonSeps.getInstance().COLON_SEP)
        self.MOUSE_RELEASED_LABEL = "MouseReleased" + java_str(CommonSeps.getInstance().COLON_SEP)
        self.MOUSE_CLICKED_LABEL = "MouseClicked" + java_str(CommonSeps.getInstance().COLON_SEP)
        self.MOUSE_DRAGGED_LABEL = "MouseDragged" + java_str(CommonSeps.getInstance().COLON_SEP)
        self.MOUSE_MOVED_LABEL = "MouseMoved" + java_str(CommonSeps.getInstance().COLON_SEP)

    def __init__(self):
        MouseStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return MouseStrings.instance
# from org.allbinary.string.CommonSeps import CommonSeps


def _MouseStrings_instance():
    return MouseStrings()

lazy_static(MouseStrings, "instance", _MouseStrings_instance)

