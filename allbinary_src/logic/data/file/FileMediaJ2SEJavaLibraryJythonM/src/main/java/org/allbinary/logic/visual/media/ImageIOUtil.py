# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.visual.media

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class ImageIOUtil(object):
    

    # throws Exception
    @staticmethod
    @java_hints(file="AbFile")
    def read(file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        return ImageIO.read(AbFileNativeUtil.get(file))
    

    # throws Exception
    @staticmethod
    @java_hints(renderedImage="RenderedImage", name="str", file="AbFile")
    def write(renderedImage, name, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        return ImageIO.write(renderedImage, name, AbFileNativeUtil.get(file))
# from java.awt.image.BufferedImage import BufferedImage
# from java.awt.image.RenderedImage import RenderedImage
# from javax.imageio.ImageIO import ImageIO
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil


