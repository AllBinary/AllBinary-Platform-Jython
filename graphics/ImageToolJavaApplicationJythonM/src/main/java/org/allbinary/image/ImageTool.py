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
# package org.allbinary.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class ImageTool(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        ImageTool._init_fields(self)
    

    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.org.allbinary.thread.ARunnable import ARunnable
        from ab.org.allbinary.image.gui.ImageToolJFrame import ImageToolJFrame
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        class _JavaListenerN65809(ARunnable):
            
            

            def run(self):
                from ab.org.allbinary.image.gui.ImageToolJFrame import ImageToolJFrame
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                from ab.org.allbinary.string.CommonStrings import CommonStrings
                logUtil = LogUtil.getInstance()
                commonStrings = CommonStrings.getInstance()
                try:
                    logUtil.putF(commonStrings.START, self, commonStrings.RUN)
                    ImageToolJFrame().setVisible(True)
                except Exception as e:
                    logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
        EventQueue.invokeLater(_JavaListenerN65809()
            )
# from org.allbinary.thread.ARunnable import ARunnable
# from org.allbinary.image.gui.ImageToolJFrame import ImageToolJFrame
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from java.awt.EventQueue import EventQueue


