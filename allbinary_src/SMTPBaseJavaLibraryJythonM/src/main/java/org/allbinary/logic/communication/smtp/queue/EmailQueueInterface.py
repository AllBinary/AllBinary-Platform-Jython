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
# package org.allbinary.logic.communication.smtp.queue

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class EmailQueueInterface(object):
    

    # throws Exception
    def offer(self, emailInterface):
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        raise NotImplementedError()
    

    # throws Exception
    def remove(self):
        from ab.org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface
        raise NotImplementedError()
# from org.allbinary.logic.communication.smtp.EmailInterface import EmailInterface


