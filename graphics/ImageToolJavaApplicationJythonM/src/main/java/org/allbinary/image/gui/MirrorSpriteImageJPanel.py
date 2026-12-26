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
# package org.allbinary.image.gui

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.image.ImageProcessorInputCompositeInterface import ImageProcessorInputCompositeInterface
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class MirrorSpriteImageJPanel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JPanel, ImageProcessorInputCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("imageStrings", None)
        vars(self).setdefault("imageProcessorInput", None)
        vars(self).setdefault("result", None)
        vars(self).setdefault("generateJButton", None)
        vars(self).setdefault("horizontalJCheckBox", None)
        vars(self).setdefault("imageHeightIsFrameSizeJCheckBox", None)
        vars(self).setdefault("jLabel2", None)
        vars(self).setdefault("jLayeredPane1", None)
        vars(self).setdefault("jPanel1", None)
        vars(self).setdefault("jPanel2", None)
        vars(self).setdefault("jPanel3", None)
        vars(self).setdefault("verticleJCheckBox", None)
        vars(self).setdefault("writeOverOriginalJCheckBox", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.ImageStrings import ImageStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.imageStrings = ImageStrings.getInstance()
        if "imageProcessorInput" not in vars(self): self.imageProcessorInput = None
        if "result" not in vars(self): self.result = None
        if "generateJButton" not in vars(self): self.generateJButton = None
        if "horizontalJCheckBox" not in vars(self): self.horizontalJCheckBox = None
        if "imageHeightIsFrameSizeJCheckBox" not in vars(self): self.imageHeightIsFrameSizeJCheckBox = None
        if "jLabel2" not in vars(self): self.jLabel2 = None
        if "jLayeredPane1" not in vars(self): self.jLayeredPane1 = None
        if "jPanel1" not in vars(self): self.jPanel1 = None
        if "jPanel2" not in vars(self): self.jPanel2 = None
        if "jPanel3" not in vars(self): self.jPanel3 = None
        if "verticleJCheckBox" not in vars(self): self.verticleJCheckBox = None
        if "writeOverOriginalJCheckBox" not in vars(self): self.writeOverOriginalJCheckBox = None
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def __init__(self, imageProcessorInput):
        MirrorSpriteImageJPanel._java_defaults(self)
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        super(MirrorSpriteImageJPanel, self).__init__()
        MirrorSpriteImageJPanel._init_fields(self)
        self.logUtil.putF("Starting", self, self.commonStrings.CONSTRUCTOR)
        self.initComponents()
        self.imageProcessorInput = imageProcessorInput
    

    def process(self):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.BufferedImageUtil2 import BufferedImageUtil2
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        from ab.org.allbinary.media.image.MirrorImageUtil import MirrorImageUtil
        _java_listener_owner = self
        class _JavaListenerN66501(JavaThread):
            
            

            def run(self):
                from ab.java.io.File import File
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                from ab.org.allbinary.media.image.BufferedImageUtil2 import BufferedImageUtil2
                from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
                from ab.org.allbinary.media.image.MirrorImageUtil import MirrorImageUtil
                logUtil = LogUtil.getInstance()
                try:
                    generatedBufferedImageArray = None
                    imageProcessorInput = _java_listener_owner.getImageProcessorInput()
                    bufferedImageArray = imageProcessorInput.getBufferedImageArray()
                    for index in range(0, len(bufferedImageArray)):
                        generatedBufferedImageArray = MirrorImageUtil.getInstance().getImages(bufferedImageArray[index], java_predicate(_java_listener_owner.verticleJCheckBox, "isSelected"), java_predicate(_java_listener_owner.horizontalJCheckBox, "isSelected"))
                        _java_listener_owner.result = BufferedImageUtil2.getInstance().createSpriteImage(generatedBufferedImageArray)
                        _java_listener_owner.getParent().repaint()
                        file = imageProcessorInput.getFiles()[index]
                        if not (java_predicate(_java_listener_owner.writeOverOriginalJCheckBox, "isSelected")):
                            filePath = file.getAbsolutePath()
                            extensionIndex = filePath.find(_java_listener_owner.imageStrings.PNG_EXTENSION)
                            filePath = (_js if [_js for _js in (java_substring(filePath, 0, extensionIndex),)][0] is not None else "null") + "_mirror" + (_java_listener_owner.imageStrings.PNG_EXTENSION if _java_listener_owner.imageStrings.PNG_EXTENSION is not None else "null")
                            logUtil.putF("Renamed File: " + (filePath if filePath is not None else "null"), self, _java_listener_owner.commonStrings.RUN)
                            file = File(filePath)
                        isWritten = ImageIO.write(_java_listener_owner.result, _java_listener_owner.imageStrings.PNG, file)
                        logUtil.putF("File: " + java_str(file) + " Wrote: " + java_str(isWritten), self, _java_listener_owner.commonStrings.RUN)
                except Exception as e:
                    logUtil.put(_java_listener_owner.commonStrings.EXCEPTION, self, _java_listener_owner.commonStrings.RUN, e)
        _JavaListenerN66501()
            .start()
    

    def initComponents(self):
        from ab.org.jdesktop.layout.GroupLayout import GroupLayout
        from ab.org.jdesktop.layout.LayoutStyle import LayoutStyle
        self.jLayeredPane1 = JLayeredPane()
        _java_listener_owner = self
        class _JavaListenerN67740(JPanel):
            
            

            @java_hints(graphics="Graphics")
            def paint(self, graphics):
                if _java_listener_owner.result is not None:
                    graphics.drawImage(_java_listener_owner.result, 0, 0, _java_listener_owner.result.getWidth(None), _java_listener_owner.result.getHeight(None), None)
        self.jPanel1 = _JavaListenerN67740()
            
        self.jPanel2 = JPanel()
        self.imageHeightIsFrameSizeJCheckBox = JCheckBox()
        self.horizontalJCheckBox = JCheckBox()
        self.verticleJCheckBox = JCheckBox()
        self.writeOverOriginalJCheckBox = JCheckBox()
        self.generateJButton = JButton()
        self.jPanel3 = JPanel()
        self.jLabel2 = JLabel()
        jPanel1Layout = GroupLayout(self.jPanel1)
        self.jPanel1.setLayout(jPanel1Layout)
        jPanel1Layout.setHorizontalGroup(jPanel1Layout.createParallelGroup(GroupLayout.LEADING).add(0, 507, 32767))
        jPanel1Layout.setVerticalGroup(jPanel1Layout.createParallelGroup(GroupLayout.LEADING).add(0, 230, 32767))
        self.imageHeightIsFrameSizeJCheckBox.setSelected(True)
        self.imageHeightIsFrameSizeJCheckBox.setText("Image Height Is Frame Size")
        self.imageHeightIsFrameSizeJCheckBox.setEnabled(False)
        _java_listener_owner = self
        class _JavaListenerN68589(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "imageHeightIsFrameSizeJCheckBoxActionPerformed") else _java_listener_owner).imageHeightIsFrameSizeJCheckBoxActionPerformed(evt)
        self.imageHeightIsFrameSizeJCheckBox.addActionListener(_JavaListenerN68589()
            )
        self.horizontalJCheckBox.setSelected(True)
        self.horizontalJCheckBox.setText("Horizontal")
        self.horizontalJCheckBox.setEnabled(False)
        self.verticleJCheckBox.setText("Verticle")
        self.verticleJCheckBox.setEnabled(False)
        self.writeOverOriginalJCheckBox.setText("Write Over Original")
        self.generateJButton.setText("Generate")
        _java_listener_owner = self
        class _JavaListenerN68912(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "generateJButtonActionPerformed") else _java_listener_owner).generateJButtonActionPerformed(evt)
        self.generateJButton.addActionListener(_JavaListenerN68912()
            )
        jPanel2Layout = GroupLayout(self.jPanel2)
        self.jPanel2.setLayout(jPanel2Layout)
        jPanel2Layout.setHorizontalGroup(jPanel2Layout.createParallelGroup(GroupLayout.LEADING).add(jPanel2Layout.createSequentialGroup().addContainerGap(GroupLayout.DEFAULT_SIZE, 32767).add(self.verticleJCheckBox).addPreferredGap(LayoutStyle.UNRELATED).add(self.horizontalJCheckBox).addPreferredGap(LayoutStyle.RELATED).add(self.imageHeightIsFrameSizeJCheckBox).addPreferredGap(LayoutStyle.RELATED).add(self.writeOverOriginalJCheckBox).addPreferredGap(LayoutStyle.RELATED).add(self.generateJButton)))
        jPanel2Layout.setVerticalGroup(jPanel2Layout.createParallelGroup(GroupLayout.LEADING).add(jPanel2Layout.createSequentialGroup().add(jPanel2Layout.createParallelGroup(GroupLayout.BASELINE).add(self.imageHeightIsFrameSizeJCheckBox, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767).add(self.horizontalJCheckBox).add(self.verticleJCheckBox).add(self.writeOverOriginalJCheckBox).add(self.generateJButton, GroupLayout.PREFERRED_SIZE, 25, GroupLayout.PREFERRED_SIZE)).addContainerGap()))
        self.jLabel2.setText("Results:")
        jPanel3Layout = GroupLayout(self.jPanel3)
        self.jPanel3.setLayout(jPanel3Layout)
        jPanel3Layout.setHorizontalGroup(jPanel3Layout.createParallelGroup(GroupLayout.LEADING).add(jPanel3Layout.createSequentialGroup().add(self.jLabel2).addContainerGap(448, 32767)))
        jPanel3Layout.setVerticalGroup(jPanel3Layout.createParallelGroup(GroupLayout.LEADING).add(self.jLabel2))
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.LEADING).add(GroupLayout.TRAILING, layout.createSequentialGroup().addContainerGap().add(self.jPanel3, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767).addContainerGap()).add(self.jPanel1, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767).add(layout.createSequentialGroup().add(self.jPanel2, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addContainerGap(GroupLayout.DEFAULT_SIZE, 32767)))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.LEADING).add(layout.createSequentialGroup().add(self.jPanel2, GroupLayout.PREFERRED_SIZE, 25, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.RELATED).add(self.jPanel3, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.RELATED).add(self.jPanel1, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767)))
    

    @java_hints(evt="ActionEvent")
    def generateJButtonActionPerformed(self, evt):
        self.process()
    

    @java_hints(evt="ActionEvent")
    def imageHeightIsFrameSizeJCheckBoxActionPerformed(self, evt):
        pass
    

    def getImageProcessorInput(self):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        return self.imageProcessorInput
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def setImageProcessorInput(self, imageProcessorInput):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        self.imageProcessorInput = imageProcessorInput
# from java.awt.Graphics import Graphics
# from java.awt.image.BufferedImage import BufferedImage
# from java.awt.image.RenderedImage import RenderedImage
# from java.io.File import File
# from javax.imageio.ImageIO import ImageIO
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.media.image.BufferedImageUtil2 import BufferedImageUtil2
# from org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
# from org.allbinary.media.image.ImageStrings import ImageStrings
# from org.allbinary.media.image.MirrorImageUtil import MirrorImageUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from javax.swing.JButton import JButton
# from javax.swing.JCheckBox import JCheckBox
# from javax.swing.JLabel import JLabel
# from javax.swing.JLayeredPane import JLayeredPane
# from org.jdesktop.layout.GroupLayout import GroupLayout
# from org.jdesktop.layout.LayoutStyle import LayoutStyle


