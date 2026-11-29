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
# package org.allbinary.android.activity

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class SimpleProgressActivityInterface(object):
    

    def runOnUiThread(self, action):
        raise NotImplementedError()
    

    # throws Exception
    def onSetProgress(self, value, text):
        raise NotImplementedError()
    

    # throws Exception
    def onDismissProgress(self, animationSequence):
        raise NotImplementedError()
    

    # throws Exception
    def onShowProgress(self, indeterminate, animationSequence):
        raise NotImplementedError()


