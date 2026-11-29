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
# package org.allbinary.media.audio

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AllBinaryMediaManagerShutdown(object):
    instance = None
    

    # throws Exception
    @staticmethod
    def shutdown(soundsFactoryInterface):
        from ab.org.allbinary.media.audio.AllBinaryMediaManager import AllBinaryMediaManager
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonStrings = CommonStrings.getInstance()
        logUtil.putF(commonStrings.START, AllBinaryMediaManagerShutdown.instance, "shutdown")
        AllBinaryMediaManager.shutdown(soundsFactoryInterface)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _AllBinaryMediaManagerShutdown_instance():
    return AllBinaryMediaManagerShutdown()

lazy_static(AllBinaryMediaManagerShutdown, "instance", _AllBinaryMediaManagerShutdown_instance)

