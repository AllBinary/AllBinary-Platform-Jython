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
# package org.allbinary.input.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class InputImageIOInterfaceFactory(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    @java_hints(imageType="InputImageType")
    def getInstance(imageType):
        from ab.org.allbinary.input.media.image.InputImageType import InputImageType
        from ab.org.allbinary.input.media.image.InputImageType import InputImageType
        from ab.org.allbinary.input.media.image.InputImageType import InputImageType
        from ab.org.allbinary.input.media.image.capture.CapturedImageInputOutput import CapturedImageInputOutput
        from ab.org.allbinary.media.image.comparison.ComparisonImageInputOutput import ComparisonImageInputOutput
        from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesImageInputOutput import MotionRectanglesImageInputOutput
        from ab.org.allbinary.media.image.io.ImageIOInterface import ImageIOInterface
        if imageType is InputImageType.CAPTURE:
            return CapturedImageInputOutput()
        elif imageType is InputImageType.COMPARISON:
            return ComparisonImageInputOutput()
        elif imageType is InputImageType.MOTION:
            return MotionRectanglesImageInputOutput()
        else:
            raise Exception("No ImageIOInterface for: " + (_js if [_js for _js in (unicode(imageType),)][0] is not None else "null"))
# from org.allbinary.input.media.image.capture.CapturedImageInputOutput import CapturedImageInputOutput
# from org.allbinary.media.image.comparison.ComparisonImageInputOutput import ComparisonImageInputOutput
# from org.allbinary.media.image.comparison.motion.MotionRectanglesImageInputOutput import MotionRectanglesImageInputOutput
# from org.allbinary.media.image.io.ImageIOInterface import ImageIOInterface


