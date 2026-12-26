# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.opengles.RenderQualitySource import RenderQualitySource


# No demo is active unless the game supplies one. 
class BaseRenderQualitySource(RenderQualitySource):
    

    def scene(self):
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        return FrameQuality.NONE
    

    def targetMs(self):
        return 33


