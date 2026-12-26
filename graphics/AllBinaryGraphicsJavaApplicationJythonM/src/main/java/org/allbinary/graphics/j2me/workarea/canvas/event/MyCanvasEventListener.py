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
# package org.allbinary.graphics.j2me.workarea.canvas.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class MyCanvasEventListener(object):
    

    @java_hints(evt="MyCanvasEvent")
    def delete(self, evt):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(evt="MyCanvasEvent")
    def duplicate(self, evt):
        raise NotImplementedError()
    

    @java_hints(evt="MyCanvasEvent")
    def select(self, evt):
        raise NotImplementedError()
    

    @java_hints(evt="MyCanvasEvent")
    def rotate(self, evt):
        raise NotImplementedError()
    

    @java_hints(evt="MyCanvasEvent")
    def explode(self, evt):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(evt="MyCanvasEvent")
    def autoExplode(self, evt):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(evt="MyCanvasEvent")
    def center(self, evt):
        raise NotImplementedError()


