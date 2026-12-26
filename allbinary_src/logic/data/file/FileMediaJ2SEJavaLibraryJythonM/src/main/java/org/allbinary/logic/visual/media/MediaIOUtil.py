# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.visual.media

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MediaIOUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return MediaIOUtil.instance
    

    def getReaderFormatNames(self):
        return ImageIO.getReaderFormatNames()
    

    def getWriterFormatNames(self):
        return ImageIO.getWriterFormatNames()
# from javax.imageio.ImageIO import ImageIO


def _MediaIOUtil_instance():
    return MediaIOUtil()

lazy_static(MediaIOUtil, "instance", _MediaIOUtil_instance)

