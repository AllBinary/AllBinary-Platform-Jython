# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.visual.media

from __future__ import absolute_import, division, print_function, unicode_literals



class ImageIOUtil(object):
    

    # throws Exception
    @staticmethod
    def read(file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        return ImageIO.read(AbFileNativeUtil.get(file))
    

    # throws Exception
    @staticmethod
    def write(renderedImage, name, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        return ImageIO.write(renderedImage, name, AbFileNativeUtil.get(file))
# from java.awt.image.BufferedImage import BufferedImage
# from java.awt.image.RenderedImage import RenderedImage
# from javax.imageio.ImageIO import ImageIO
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil


