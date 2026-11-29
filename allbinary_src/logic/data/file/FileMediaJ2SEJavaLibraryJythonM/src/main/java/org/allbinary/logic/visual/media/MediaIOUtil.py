# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.visual.media

from __future__ import absolute_import, division, print_function, unicode_literals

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

