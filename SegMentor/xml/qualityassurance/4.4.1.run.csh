#! /bin/csh -f
#*********************************************************************
#                                                     21 December 2012
#               Andrew J. Worth
#               andy@neuromorphometrics.com
#
#               Neuromorphometrics
#               22 Westminster Street
#               Somerville, MA  02144-1630  USA
#
#               http://neuromorphometrics.com
#
#*********************************************************************
#*                                                                   *
#*  (c) Copyright 2012 Neuromorphometrics      All rights reserved   *
#*                                                                   *
#*********************************************************************

# run this file from the main project directory

set NVM = ~/Development/src/NVM-osx/nvm.app/Contents/MacOS/nvm

#setenv MallocScribble yes
#setenv MallocPreScribble yes
#setenv MallocGuardEdges yes
#setenv MallocStackLogging yes
#setenv MallocStackLoggingNoCompact yes
#setenv MallocErrorAbort yes

set HERE = `pwd`
echo HERE is $HERE
set ME = $HERE/$0
echo ME is $ME

set DATE = `date '+%y%m%d%H%M%S'`

set SMPATH     = "xml/qualityassurance"
set TARDIRNAME = "Archive/tars_before_4.4.1.run.csh"
set NOTESTAIL  = "Notations.xml"

set S1NUM = "4.4.1.e1"

# Make sure tar directory exists
if ( ! -e $TARDIRNAME ) then
  echo mkdir -p $TARDIRNAME
  mkdir -p $TARDIRNAME
endif

# Check for recovery command line argument
set RECOVER = "no"
if ( "$1" == "-r" ) then
  set RECOVER = "yes"
endif

#source completeScanList

# test run
set DATA = ( \
1016 2 glm \
)

# rest to run
set DATA = ( \
1012 2 glm \
1013 2 glm \
1014 2 glm \
1015 2 glm \
1016 2 glm \
1017 2 glm \
1018 2 glm \
1019 2 glm \
1020 2 glm \
1021 2 glm \
1022 2 glm \
1023 2 glm \
1024 2 glm \
1025 2 glm \
1026 2 glm \
1027 2 glm \
1028 2 glm \
)

# test run
set DATA = ( \
1020 2 glm \
)

while ( $#DATA != 0 )

  set PID  = $DATA[1]
  set SCN  = $DATA[2]
  set SEG  = $DATA[3]
  echo Now doing: $PID $SCN $SEG

  set OTLPATH    = "Data/$PID/$SCN/otl"
  set FIRSTTFILE = "$TARDIRNAME/First-${PID}_${SCN}_${SEG}_otl.tgz"
  set TFILE      = "$TARDIRNAME/${PID}_${SCN}_${SEG}_otl.tgz"
  set LOG        = "$TARDIRNAME/${PID}_${SCN}_${SEG}.txt"
  set NOTESTAR   = "$TARDIRNAME/${PID}_${SCN}_${SEG}_${NOTESTAIL}.tgz"

  # Make sure the log file doesn't exist already because we're
  # appending to it (save the old one if re-doing)
  if ( -e $LOG ) then
    mv $LOG $LOG.$DATE
  endif

  # Make sure recovery tar file exists, this will never be deleted
  if ( ! -e $FIRSTTFILE ) then
    echo tar zcf $FIRSTTFILE $OTLPATH
    tar zcf $FIRSTTFILE $OTLPATH
  else
    echo 
  endif
  # Recovery using first tar file
  if ( "$RECOVER" == "yes" ) then
    echo rm -rf $OTLPATH
    rm -rf $OTLPATH
    echo tar zxf $FIRSTTFILE $OTLPATH
    tar zxf $FIRSTTFILE $OTLPATH
  endif

  # Save a backup copy of the CURRENT outlines just before running
  if ( -e $TFILE ) then
    echo rm $TFILE
    rm $TFILE
  endif
  echo tar zcf $TFILE $OTLPATH
  tar zcf $TFILE $OTLPATH


  #----------
  #  Do it!
  #----------
  echo " "
  echo " Set Left-Right and save Notes"
  echo "------------------------------------------------------------"
  set SFILE = "$SMPATH/${S1NUM}.CheckLeftRight.xml"
 
  # Run nvm
  echo nvm -v -outlineMult 2 -ignoreUnlabeledOtls -noUI -noReRun -loadScript $SFILE $PID $SCN 
  echo nvm -v -outlineMult 2 -ignoreUnlabeledOtls -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
  $NVM -v -outlineMult 2 -ignoreUnlabeledOtls -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
 

  echo " "
  echo " Tar myself, Notations files and SegMentor scripts"
  echo "------------------------------------------------------------"
  tar zcf $NOTESTAR $ME \
          $OTLPATH/${SEG}_Notations.${S1NUM}.xml \
          "SegMentor/$SMPATH/${S1NUM}.CheckLeftRight.xml"


  shift DATA
  shift DATA
  shift DATA

#       echo PRESS RETURN TO CONTINUE
#       echo $<
end

echo " "
echo " "
echo "------------------------------------------------------------"
echo " Summary for each scan"
echo "------------------------------------------------------------"
echo " "
echo "The outline files have been corrected to remove errors"
echo "  in setting left and right."
echo " "
echo "There is a Notation files that shows what was changed."
echo " "
echo "  glm_Notations.4.4.1.e1.xml"
echo " "
